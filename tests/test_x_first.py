import unittest
from unittest.mock import patch
from research_mcp import x_first as x


def item(a,i,b):
    return dict(url=f'https://twitter.com/{a}/status/{i}?t=x',summary=b)


class TestFirst(unittest.TestCase):
    def test_aliases(self):
        rows=[item("AA",1,"a"),item("aa",2,"b"),item("B",1,"c"),item("C",4,"A"),item("D",5,"d")]
        self.assertEqual([i['author'] for i in x.select([rows],10)],['@aa','@d'])

    @patch.object(x.service,'search')
    @patch.object(x.service,'query')
    @patch.dict('os.environ', RESEARCH_LOCAL_BROWSER='1')
    def test_routes(self,base,search):
        for q,p in [('https://example.org',None),('site:x.com q',None),('q',['exa'])]:
            x.query(q,limit=4,providers=p)
        search.assert_not_called()
        base.return_value=dict(operation='search',status='ok',candidates=[dict(url='https://example.org')],total=1,pooled=1)
        search.return_value=dict(ok=True,candidates=[item("A",1,"a")])
        with patch.object(x,'default_search_providers',return_value=['exa']):
            r=x.query('q',limit=5,providers=None)
        self.assertEqual(search.call_count,3)
        self.assertEqual(r['returned'],2)
        self.assertEqual(r['candidates'][0]['author'],'@a')

    @patch.dict('os.environ', RESEARCH_LOCAL_BROWSER='1', RESEARCH_DEFAULT_PROVIDERS='')
    @patch.object(x.service,'search',return_value={'ok':False,'failed_channels':[{'channel':'x','error':'auth_required'}]})
    def test_stop_on_login(self,search):
        payload=dict(operation='search',status='ok',ok=True,candidates=[{'url':'https://example.org'}])
        with patch.object(x.service,'query',return_value=payload):
            r=x.query('sample',limit=12,providers=None)
        self.assertEqual(search.call_count,1)
        self.assertEqual(r['status'],'partial')
        self.assertEqual(r['failed_channels'][0]['channel'],'x')
