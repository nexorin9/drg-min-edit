"""CSP求解器测试"""
import pytest
from src.csp_solver import CSPSolver


class TestCSPSolver:
    def setup_method(self):
        self.solver = CSPSolver()
        self.order_costs = {"D001": 2500.0, "D002": 3200.0, "A001": 25.0, "A002": 18.0, "B001": 20.0}

    def test_simple_case(self):
        """测试简单场景"""
        result = self.solver.solve_min_edit(
            current_orders=["A001", "A002"],
            order_costs=self.order_costs,
            target_drg_required_ops=["D001"],
            target_drg_excluded_ops=[],
            all_available_orders=["A001", "A002", "D001"],
            max_add=2,
            max_remove=2
        )
        assert result is not None
        assert "D001" in result.to_add

    def test_no_change_needed(self):
        """测试无需改动场景"""
        result = self.solver.solve_min_edit(
            current_orders=["D001"],
            order_costs=self.order_costs,
            target_drg_required_ops=["D001"],
            target_drg_excluded_ops=[],
            all_available_orders=["D001"],
            max_add=1,
            max_remove=1
        )
        assert result is not None
        assert result.total_changes == 0

    def test_removal_required(self):
        """测试需要删除场景"""
        result = self.solver.solve_min_edit(
            current_orders=["D001", "D002"],
            order_costs=self.order_costs,
            target_drg_required_ops=[],
            target_drg_excluded_ops=["D001"],
            all_available_orders=["D001", "D002"],
            max_add=1,
            max_remove=2
        )
        assert result is not None
        assert "D001" in result.to_remove


if __name__ == "__main__":
    pytest.main([__file__, "-v"])