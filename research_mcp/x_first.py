"""Local X posts first. Preserve explicit providers and URL reads."""
import os
import re
from itertools import zip_longest

from . import service
from .research import default_search_providers

POST = re.compile(r'https?://(?:www\.|mobile\.)?(?:x\.com|twitter\.com)/([\w]+)/status/(\d+)(?:[/?#].*)?$', re.I)


def select(groups, cap):
    authors, ids, texts = set(), set(), set()
    for batch in zip_longest(*groups):
        for row in batch:
            match = POST.fullmatch((row or {}).get('url', ''))
            if not match:
                continue
            user, post = match.groups()
            user = user.lower()
            body = ' '.join((row.get('summary') or row.get('title') or '').lower().split())
            if user == 'i' or user in authors or post in ids or (body and body in texts):
                continue
            authors.add(user)
            ids.add(post)
            texts.add(body)
            yield dict(row, url=f'https://x.com/{user}/status/{post}', author='@'+user)
            if len(ids) >= cap:
                return


def query(q, *, limit, providers, **age):
    def base():
        return service.query(q, limit=limit, providers=providers, **age)
    if (providers is not None or not isinstance(q, str) or not q.strip()
            or q.strip().startswith(('http://','https://')) or 'site:' in q.lower()
            or os.getenv('RESEARCH_LOCAL_BROWSER') != '1' or type(limit) is not int
            or os.getenv('RESEARCH_DEFAULT_PROVIDERS') or 'x' in default_search_providers()
            or len(q) > 450):
        return base()

    results = []
    for angle in ('', '("vs" OR "实测" OR "对比" OR "benchmark")', '("cost" OR "failure" OR "缺点" OR "问题")'):
        r = service.search(f'{q.strip()} {angle}'.strip(), limit=10, providers=['x'], **age)
        results.append(r)
        if not r.get('ok') or limit < 5:
            break
    out = base()
    if out.get('operation') != 'search' or 'candidates' not in out:
        return out
    groups = [r.get('candidates', []) for r in results]
    other = []
    more = []
    for item in out['candidates']:
        (more if POST.fullmatch(item.get('url','')) else other).append(item)
    posts = list(select(groups+[more], min(10, max(1, limit-2))))
    failed = sum(not r.get('ok') for r in results)
    out.setdefault('display_notes', []).append(
        f'X 优先（站内或公开索引）{len(results)} 个角度，失败 {failed}，候选账号 {len(posts)}。'
        + ('不足 5 个，需补查。' if len(posts)<5 else '')
        + '核对原帖、相关性及转载关系后再统计独立观点。')
    out.setdefault('attempted_channels', []).insert(0, 'x')
    if failed == len(results):
        failures = results[0].get('failed_channels') or [{'channel':'x', 'error':'unavailable'}]
        out.setdefault('failed_channels', []).extend(failures)
    else:
        out.setdefault('succeeded_channels', []).insert(0, 'x')
        out['errors'] = [e for e in out.get('errors', []) if e.get('code') != 'ALL_CHANNELS_FAILED']
        out['ok'] = True
    for key in ('attempted_channels', 'failed_channels', 'succeeded_channels'):
        out[key+'_count'] = len(out.get(key, []))
    if out.get('ok'):
        out['status'] = ('partial' if failed or out.get('failed_channels')
                         else 'ok' if posts or other else 'empty')
    if posts:
        combined = posts + other
        extra = len(posts) - len(more)
        out['candidates'] = combined[:limit]
        out['returned'] = len(out['candidates'])
        for key in ('total','pooled'):
            out[key] = out.get(key,0) + extra
        if len(combined)>limit:
            out['truncated'] = True
            if 'limit' not in out['truncated_by']:
                out['truncated_by'].append('limit')
    return out
