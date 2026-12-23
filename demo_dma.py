"""
双均线策略 — DemoDMA 的简化版
快线上穿慢线做多，快线下穿慢线做空
用于测试 Orca 项目显示效果
"""
from pythongo.base import BaseStrategy, BaseParams
from pythongo.classdef import Kline, Order


class DemoDMAParams(BaseParams):
    """策略参数"""
    fast_period: int = 5       # 快线周期
    slow_period: int = 20      # 慢线周期
    volume: int = 1            # 每次下单手数


class DemoDMA(BaseStrategy):
    """双均线策略"""

    def on_start(self):
        self.params = DemoDMAParams()
        self.fast_line = []
        self.slow_line = []
        self.position = 0  # 0=空仓, 1=多头, -1=空头
        print(f"[DemoDMA] 启动: fast={self.params.fast_period}, slow={self.params.slow_period}")

    def on_bar(self, kline: Kline):
        # 收集收盘价
        self.fast_line.append(kline.close)
        self.slow_line.append(kline.close)

        # 数据不够时不算
        if len(self.fast_line) < self.params.slow_period:
            return

        # 计算均线（简单平均）
        ma_fast = sum(self.fast_line[-self.params.fast_period:]) / self.params.fast_period
        ma_slow = sum(self.slow_line[-self.params.slow_period:]) / self.params.slow_period

        # 金叉：快线从下往上穿过慢线
        prev_fast = sum(self.fast_line[-self.params.fast_period - 1:-1]) / self.params.fast_period
        prev_slow = sum(self.slow_line[-self.params.slow_period - 1:-1]) / self.params.slow_period

        if prev_fast <= prev_slow and ma_fast > ma_slow:
            if self.position <= 0:
                self.send_order(direction=1, offset=0, volume=self.params.volume, price=kline.close)
                self.position = 1
                print(f"[DemoDMA] 金叉做多 @ {kline.close}")

        # 死叉：快线从上往下穿过慢线
        elif prev_fast >= prev_slow and ma_fast < ma_slow:
            if self.position >= 0:
                self.send_order(direction=-1, offset=0, volume=self.params.volume, price=kline.close)
                self.position = -1
                print(f"[DemoDMA] 死叉做空 @ {kline.close}")

    def on_order(self, order: Order):
        print(f"[DemoDMA] 委托回报: {order.direction} {order.volume}手 @ {order.price}")

    def on_stop(self):
        print("[DemoDMA] 策略停止")