"""DRG规则引擎测试"""
import pytest
from src.drg_rules import DRGRuleEngine
from src.data_simulator import DataSimulator, Order


class TestDRGRuleEngine:
    def setup_method(self):
        self.engine = DRGRuleEngine()

    def test_get_mdc_from_orders(self):
        mdc = self.engine.get_mdc_from_orders(["D001"])
        assert mdc == "MDCK"

    def test_classify_patient(self):
        sim = DataSimulator()
        p = sim.generate_patient()
        p.orders = [Order('D001', '阑尾切除术', 'surgery', '外科', 2500.0)]
        drg = self.engine.classify_patient(p)
        assert drg is not None
        assert drg.mdc == "MDCK"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])