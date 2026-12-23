import unittest
from agent_budget import simulate, Step, Limits

class BudgetTests(unittest.TestCase):
    def test_completion(self):
        self.assertEqual(simulate([Step("answer", 2, True)], Limits(1,2)).status, "complete")
    def test_cost_gate(self):
        history = []
        report = simulate([Step("a",2), Step("b",2)], Limits(2,3), history.append)
        self.assertEqual(report.credits_used,2)
        self.assertEqual(report.status,"credit_limit")
        self.assertEqual(len(history),1)
    def test_step_gate(self):
        self.assertEqual(simulate([Step("a",0)], Limits(0,0)).status, "step_limit")
    def test_invalid_step(self):
        self.assertEqual(simulate([Step("a",-1)], Limits(1,0)).status, "invalid_step")
    def test_invalid_limits(self):
        for a,b in [(-1,2),(1,-2),(True,2),(1,0.5)]:
            with self.assertRaises(ValueError):
                Limits(a,b)
    def test_abort_on_tool_error(self):
        def fail(_): raise RuntimeError()
        self.assertEqual(simulate([Step("a",1)],Limits(1,1),fail).status,"tool_error")
    def test_early_completion(self):
        r = simulate([Step("answer",1,True), Step("later",1)], Limits(2,2))
        self.assertEqual(r.executed,["answer"])

if __name__ == "__main__":
    unittest.main()
