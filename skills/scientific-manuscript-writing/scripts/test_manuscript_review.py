import unittest
from manuscript_review import rows, select, unresolved
from work_order import ROUTES, order


class EditorialReviewTests(unittest.TestCase):
    def test_matrix(self):
        counts = [7,7,8,6,5,6,6,8,8,8,8,7,8,10,7,6,6,7,5,9]
        expected = [f"{i}.{j}" for i,n in enumerate(counts,1) for j in range(1,n+1)]
        expected += [f"A.{i}" for i in range(1,7)] + ["B"]
        self.assertEqual([r[0] for r in rows()], expected)
        for key, routes, action, _ in rows():
            self.assertTrue(set(routes) <= set(ROUTES))
            self.assertTrue(action.strip())
        for i in range(1,21):
            checks = [x.split()[0] for k,_,_,q in rows() if k.startswith(f"{i}.") and q for x in q.split(", ")]
            self.assertCountEqual(checks, [f"Q{j}" for j in range(1,11)])

    def test_routing(self):
        self.assertEqual(len(select(ROUTES)),149)
        for task, key in [("submit","14.7"),("editor","16.5"),("graphical","12.6"),
                          ("response","20.7"),("plan","4.3"),("write","10.4")]:
            self.assertIn(f"[{key}]", "\n".join(order([task])))
        self.assertNotIn("16.5",select(["figure"]))

    def test_block_unverified(self):
        record = {key:dict(status="verified", basis="synthetic review fixture") for key in select(["submit"])}
        self.assertFalse(unresolved(["submit"],record))
        record["14.7"]["basis"] = ""
        del record["15.5"]
        self.assertEqual(unresolved(["submit"],record),["14.7","15.5"])
