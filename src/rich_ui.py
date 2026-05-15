"""Rich彩色UI输出"""
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.tree import Tree
from typing import List


class ChangeSuggestion:
    """改动建议"""
    def __init__(self, action: str, order_code: str, order_name: str, reason: str, cost_impact: float):
        self.action = action
        self.order_code = order_code
        self.order_name = order_name
        self.reason = reason
        self.cost_impact = cost_impact


class RichUI:
    """Rich彩色UI输出"""

    def __init__(self):
        self.console = Console()

    def print_header(self, title: str):
        self.console.print(f"\n[bold cyan]{title}[/bold cyan]\n")

    def print_patient_info(self, patient_id: str, age: int, gender: str, main_diag: str):
        self.console.print(f"患者ID: [yellow]{patient_id}[/yellow] | 年龄: {age} | 性别: {gender} | 主诊断: [red]{main_diag}[/red]")

    def print_current_orders(self, orders: List[str], order_names: dict):
        table = Table(title="[bold]当前医嘱列表[/bold]")
        table.add_column("编码", style="cyan")
        table.add_column("名称", style="white")
        table.add_column("类别", style="magenta")

        for code in orders:
            name_data = order_names.get(code, (code, "other"))
            name = name_data[0] if isinstance(name_data, tuple) else name_data
            cat = self._get_category(code)
            table.add_row(code, name, cat)

        self.console.print(table)

    def print_drgs_comparison(self, current_drg: str, current_weight: float, target_drg: str, target_weight: float):
        improvement = target_weight - current_weight
        self.console.print(f"\n[bold]DRG分组对比:[/bold]")
        self.console.print(f"  当前: [red]{current_drg}[/red] (权重: {current_weight})")
        self.console.print(f"  目标: [green]{target_drg}[/green] (权重: {target_weight})")
        if improvement > 0:
            self.console.print(f"  预期权重提升: [green]+{improvement:.2f}[/green]")
        elif improvement < 0:
            self.console.print(f"  预期权重变化: [yellow]{improvement:.2f}[/yellow]")

    def print_change_suggestions(self, suggestions: List[ChangeSuggestion]):
        if not suggestions:
            self.console.print("[green]无需改动，已满足目标DRG条件[/green]")
            return

        remove_tree = Tree("[bold red]需删除的医嘱:[/bold red]")
        add_tree = Tree("[bold green]需新增的医嘱:[/bold green]")

        for s in suggestions:
            cost_str = f"({s.cost_impact:+,.0f}元)"
            if s.action == "remove":
                remove_tree.add(f"[red]✗[/red] {s.order_name} [cyan]{s.order_code}[/cyan] {cost_str} - {s.reason}")
            else:
                add_tree.add(f"[green]✓[/green] {s.order_name} [cyan]{s.order_code}[/cyan] {cost_str} - {s.reason}")

        self.console.print(remove_tree)
        self.console.print(add_tree)

    def print_summary(self, total_changes: int, cost_before: float, cost_after: float, solve_time_ms: float):
        cost_change = cost_after - cost_before
        panel = Panel(
            f"[bold]汇总报告[/bold]\n"
            f"总改动数: [yellow]{total_changes}[/yellow] 项\n"
            f"费用变动: [cyan]{cost_before:,.0f}[/cyan] → [cyan]{cost_after:,.0f}[/cyan] ([{'+' if cost_change >= 0 else ''}{cost_change:,.0f}])\n"
            f"求解耗时: [magenta]{solve_time_ms:.0f}[/magenta] ms",
            title="[bold]DRG-MinEdit 结果[/bold]"
        )
        self.console.print(panel)

    def print_error(self, message: str):
        self.console.print(f"[bold red]错误:[/bold red] {message}")

    def print_info(self, message: str):
        self.console.print(f"[blue]ℹ[/blue] {message}")

    def _get_category(self, code: str) -> str:
        if code.startswith("D"): return "手术"
        elif code.startswith("C"): return "操作"
        elif code.startswith("B"): return "检查"
        elif code.startswith("A"): return "药品"
        return "其他"


if __name__ == "__main__":
    ui = RichUI()
    ui.print_header("DRG-MinEdit 测试")
    ui.print_info("UI组件测试完成")