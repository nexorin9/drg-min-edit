"""CSP约束求解器 - 求解DRG医嘱最小改动问题"""
from typing import List, Dict, Optional
from dataclasses import dataclass
from z3 import *


@dataclass
class ChangeRecommendation:
    """改动建议"""
    to_remove: List[str]
    to_add: List[str]
    total_changes: int
    cost_before: float
    cost_after: float


class CSPSolver:
    """约束求解器 - 最小改动问题"""

    def solve_min_edit(
        self,
        current_orders: List[str],
        order_costs: Dict[str, float],
        target_drg_required_ops: List[str],
        target_drg_excluded_ops: List[str],
        all_available_orders: List[str],
        max_add: int = 5,
        max_remove: int = 5
    ) -> Optional[ChangeRecommendation]:
        """求解最小改动方案"""
        opt = Optimize()

        # 决策变量: 是否删除当前医嘱, 是否新增医嘱
        remove_vars = {o: Bool(f"remove_{o}") for o in current_orders}
        add_vars = {o: Bool(f"add_{o}") for o in all_available_orders}

        # 约束: 最终状态必须满足目标DRG
        # 必需操作必须在最终状态中
        for req_op in target_drg_required_ops:
            if req_op in current_orders:
                # 如果在当前医嘱中，则不能删除它
                opt.add(remove_vars[req_op] == False)
            elif req_op in all_available_orders:
                # 不在当前医嘱中，则必须添加
                opt.add(add_vars[req_op] == True)

        # 排除操作不能存在于最终状态
        for excl_op in target_drg_excluded_ops:
            if excl_op in current_orders:
                opt.add(remove_vars[excl_op] == True)

        # 数量限制
        opt.add(Sum([If(remove_vars[o], 1, 0) for o in current_orders]) <= max_remove)
        opt.add(Sum([If(add_vars[o], 1, 0) for o in all_available_orders]) <= max_add)

        # 优化目标: 最小化总改动数
        remove_count = Sum([If(remove_vars[o], 1, 0) for o in current_orders]) if current_orders else IntVal(0)
        add_count = Sum([If(add_vars[o], 1, 0) for o in all_available_orders]) if all_available_orders else IntVal(0)
        total_changes = remove_count + add_count
        opt.minimize(total_changes)

        # 求解
        if opt.check() == sat:
            model = opt.model()

            to_remove = [o for o in current_orders if model.evaluate(remove_vars[o])]
            to_add = [o for o in all_available_orders if model.evaluate(add_vars[o])]

            cost_before = sum(order_costs.get(o, 0) for o in current_orders)
            final_orders = set(current_orders) - set(to_remove) | set(to_add)
            cost_after = sum(order_costs.get(o, 0) for o in final_orders)

            return ChangeRecommendation(
                to_remove=to_remove,
                to_add=to_add,
                total_changes=len(to_remove) + len(to_add),
                cost_before=cost_before,
                cost_after=cost_after
            )
        return None


if __name__ == "__main__":
    solver = CSPSolver()
    result = solver.solve_min_edit(
        current_orders=["A001", "B001"],
        order_costs={"A001": 25, "B001": 20, "D001": 2500},
        target_drg_required_ops=["D001"],
        target_drg_excluded_ops=[],
        all_available_orders=["A001", "B001", "D001"],
        max_add=3,
        max_remove=3
    )
    if result:
        print(f"删除: {result.to_remove}")
        print(f"新增: {result.to_add}")
        print(f"总改动: {result.total_changes}")
    else:
        print("无解")