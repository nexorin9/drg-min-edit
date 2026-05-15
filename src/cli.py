"""CLI入口"""
import argparse
import time

from .rich_ui import RichUI
from .data_simulator import DataSimulator, Order
from .drg_rules import DRGRuleEngine
from .csp_solver import CSPSolver
from .interpreter import Interpreter


class DRGMinEditCLI:
    """DRG-MinEdit CLI"""

    def __init__(self):
        self.ui = RichUI()
        self.sim = DataSimulator()
        self.drg_engine = DRGRuleEngine()
        self.solver = CSPSolver()
        self.interpreter = Interpreter()

        self.all_orders = [
            "D001", "D002", "D003", "D004", "D005",
            "C001", "C002", "C003", "C004", "C005",
            "B001", "B002", "B003", "B004", "B005", "B006", "B007", "B008",
            "A001", "A002", "A003", "A004", "A005", "A006", "A007", "A008",
        ]

        self.order_costs = self.interpreter.ORDER_COST_MAP

    def run_single_patient(self, patient, target_drg_code: str):
        """对单个患者执行分析"""
        self.ui.print_header("DRG医嘱最小改动求解")
        self.ui.print_patient_info(patient.patient_id, patient.age, patient.gender, patient.main_diagnosis.code)

        current_orders = [o.code for o in patient.orders]
        self.ui.print_current_orders(current_orders, self.interpreter.ORDER_NAME_MAP)

        current_drg = self.drg_engine.classify_patient(patient)
        if current_drg:
            self.ui.console.print(f"\n当前DRG: [red]{current_drg.code}[/red] {current_drg.name} (权重: {current_drg.weight})")
        else:
            self.ui.console.print("\n当前DRG: [yellow]无法分类[/yellow]")

        target_drg = self.drg_engine.DRG_GROUPS.get(target_drg_code)
        if not target_drg:
            self.ui.print_error(f"无效的DRG编码: {target_drg_code}")
            self.ui.console.print(f"可用DRG: {', '.join(self.drg_engine.DRG_GROUPS.keys())}")
            return

        self.ui.console.print(f"目标DRG: [green]{target_drg.code}[/green] {target_drg.name} (权重: {target_drg.weight})")

        if current_drg:
            self.ui.print_drgs_comparison(current_drg.code, current_drg.weight, target_drg.code, target_drg.weight)

        start_time = time.time()
        result = self.solver.solve_min_edit(
            current_orders=current_orders,
            order_costs=self.order_costs,
            target_drg_required_ops=target_drg.required_ops,
            target_drg_excluded_ops=target_drg.excluded_ops,
            all_available_orders=self.all_orders,
            max_add=5,
            max_remove=5
        )
        solve_time = (time.time() - start_time) * 1000

        if result:
            suggestions = self.interpreter.interpret_change_list(result.to_remove, result.to_add, target_drg.code)
            self.ui.console.print()
            self.ui.print_change_suggestions(suggestions)
            self.ui.print_summary(result.total_changes, result.cost_before, result.cost_after, solve_time)
        else:
            self.ui.print_error("无法找到满足条件的改动方案")
            self.ui.console.print("[yellow]可能原因：目标DRG与当前诊疗信息不兼容[/yellow]")

    def run_batch(self, n: int, target_drg_code: str):
        """批量测试"""
        self.ui.print_header(f"批量测试 ({n} 名患者)")

        patients = self.sim.generate_batch(n)
        solved = failed = 0

        for p in patients:
            self.ui.console.print(f"\n{'='*60}")
            self.ui.print_patient_info(p.patient_id, p.age, p.gender, p.main_diagnosis.code)

            current_orders = [o.code for o in p.orders]
            target_drg = self.drg_engine.DRG_GROUPS.get(target_drg_code)

            if not target_drg:
                self.ui.print_error(f"无效DRG: {target_drg_code}")
                continue

            start_time = time.time()
            result = self.solver.solve_min_edit(
                current_orders=current_orders,
                order_costs=self.order_costs,
                target_drg_required_ops=target_drg.required_ops,
                target_drg_excluded_ops=target_drg.excluded_ops,
                all_available_orders=self.all_orders,
                max_add=5,
                max_remove=5
            )
            solve_time = (time.time() - start_time) * 1000

            if result:
                solved += 1
                self.ui.console.print(f"[green]✓[/green] 求解成功: 删除{len(result.to_remove)}项, 新增{len(result.to_add)}项, 耗时{solve_time:.0f}ms")
            else:
                failed += 1
                self.ui.console.print(f"[red]✗[/red] 无解")

        self.ui.console.print(f"\n[bold]批量测试汇总:[/bold] 成功 {solved}, 失败 {failed}")

    def run_demo(self):
        """演示模式"""
        self.ui.print_header("DRG-MinEdit 演示")

        patient = self.sim.generate_patient()
        patient.age = 55
        patient.main_diagnosis.code = "K35.0"
        patient.orders = [
            Order("A001", "头孢曲松 1g ivgtt", "medication", "内科", 25.0),
            Order("B001", "血常规", "exam", "内科", 20.0),
            Order("B002", "肝功能全套", "exam", "内科", 80.0),
        ]

        self.run_single_patient(patient, "FR19")


def main():
    parser = argparse.ArgumentParser(description="DRG医嘱最小改动求解器")
    parser.add_argument("--demo", action="store_true", help="运行演示模式")
    parser.add_argument("--patient-id", type=str, help="患者ID")
    parser.add_argument("--target-drg", type=str, default="FR19", help="目标DRG编码")
    parser.add_argument("--batch", type=int, metavar="N", help="批量测试患者数")

    args = parser.parse_args()
    cli = DRGMinEditCLI()

    if args.demo:
        cli.run_demo()
    elif args.batch:
        cli.run_batch(args.batch, args.target_drg)
    else:
        cli.run_demo()


if __name__ == "__main__":
    main()