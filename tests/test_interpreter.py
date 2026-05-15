"""解释器测试"""
import pytest
from src.interpreter import Interpreter


class TestInterpreter:
    def setup_method(self):
        self.interp = Interpreter()

    def test_interpret_removal(self):
        s = self.interp.interpret_removal("D001", "测试原因")
        assert s.action == "remove"
        assert s.order_code == "D001"
        assert "阑尾切除术" in s.order_name

    def test_interpret_addition(self):
        s = self.interp.interpret_addition("D002", "测试原因")
        assert s.action == "add"
        assert s.order_code == "D002"
        assert "胆囊切除术" in s.order_name

    def test_interpret_change_list(self):
        suggestions = self.interp.interpret_change_list(["D001"], ["D002"], "FR11")
        assert len(suggestions) == 2

    def test_get_order_info(self):
        info = self.interp.get_order_info("A001")
        assert info.code == "A001"
        assert info.name == "头孢曲松 1g ivgtt"
        assert info.category == "medication"
        assert info.cost == 25.0

    def test_cost_impact(self):
        # 移除应该产生负的费用影响（省钱）
        s_remove = self.interp.interpret_removal("D001")
        assert s_remove.cost_impact == -2500.0
        # 添加应该产生正的费用影响（花钱）
        s_add = self.interp.interpret_addition("D002")
        assert s_add.cost_impact == 3200.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])