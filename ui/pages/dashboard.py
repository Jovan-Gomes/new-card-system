
# from PyQt6.QtWidgets import (
#     QWidget, QLabel, QVBoxLayout, QHBoxLayout
# )
# from PyQt6.QtCore import Qt
# from PyQt6.QtGui import QFont

# import pyqtgraph as pg
# from datetime import date, timedelta

# from core.supabase_client import supabase


# # -----------------------------------------------------
# #                 INFO CARD WIDGET
# # -----------------------------------------------------
# class InfoCard(QWidget):
#     def __init__(self, title: str, value: str = ""):
#         super().__init__()

#         self.setFixedHeight(110)
#         self.setStyleSheet("""
#             QWidget {
#                 background-color: #2a2d3e;
#                 border-radius: 12px;
#             }
#             QLabel {
#                 color: white;
#             }
#             #titleLabel {
#                 font-size: 14px;
#                 color: #bbbbbb;
#             }
#             #valueLabel {
#                 font-size: 28px;
#                 font-weight: bold;
#             }
#         """)

#         layout = QVBoxLayout(self)
#         layout.setContentsMargins(18, 12, 18, 12)

#         self.titleLabel = QLabel(title)
#         self.titleLabel.setObjectName("titleLabel")

#         self.valueLabel = QLabel(value)
#         self.valueLabel.setObjectName("valueLabel")

#         layout.addWidget(self.titleLabel)
#         layout.addWidget(self.valueLabel)
#         layout.addStretch()

#     def updateValue(self, value: str):
#         self.valueLabel.setText(value)


# # -----------------------------------------------------
# #             7-DAY TRANSACTION CHART
# # -----------------------------------------------------
# class SevenDayChart(pg.PlotWidget):
#     def __init__(self):
#         super().__init__()

#         self.setBackground("#1e1e2f")

#         self.showGrid(x=True, y=True, alpha=0.3)
#         self.getPlotItem().setTitle("Transactions (Last 7 Days)", color="white")

#         axis_x = self.getPlotItem().getAxis("bottom")
#         axis_x.setPen(pg.mkPen(color="#aaaaaa"))
#         axis_x.setTextPen(pg.mkPen(color="#dddddd"))

#         axis_y = self.getPlotItem().getAxis("left")
#         axis_y.setPen(pg.mkPen(color="#aaaaaa"))
#         axis_y.setTextPen(pg.mkPen(color="#dddddd"))

#     def updateData(self, dates, counts):
#         self.clear()
#         self.plot(
#             list(range(len(counts))),   # X-values internally
#             counts,
#             pen=pg.mkPen(width=3),
#             symbol="o",
#             symbolSize=7
#         )
#         # Set date labels
#         self.getPlotItem().getAxis("bottom").setTicks([dates])


# # -----------------------------------------------------
# #               DASHBOARD PAGE
# # -----------------------------------------------------
# class DashboardPage(QWidget):
#     def __init__(self, user):
#         super().__init__()
#         self.user = user  # currently logged in user
#         self.buildUI()

#     # ----------------- UI LAYOUT ---------------------
#     def buildUI(self):
#         layout = QVBoxLayout(self)
#         layout.setSpacing(20)

#         # -------- Info Cards Layout --------
#         cardsLayout = QHBoxLayout()

#         self.totalCustomersCard = InfoCard("Total Customers", "0")
#         self.activeCardsCard = InfoCard("Active Cards", "0")
#         self.totalBalanceCard = InfoCard("Total Balance", "₹0")
#         self.transactionsTodayCard = InfoCard("Transactions Today", "0")

#         cardsLayout.addWidget(self.totalCustomersCard)
#         cardsLayout.addWidget(self.activeCardsCard)
#         cardsLayout.addWidget(self.totalBalanceCard)
#         cardsLayout.addWidget(self.transactionsTodayCard)

#         layout.addLayout(cardsLayout)

#         # --------------- Chart --------------------
#         self.chart = SevenDayChart()
#         self.chart.setFixedHeight(320)

#         layout.addWidget(self.chart)
#         layout.addStretch()

#     # -------------------------------------------------
#     #             REFRESH (called by MainWindow)
#     # -------------------------------------------------
#     def refreshDashboard(self):
#         self.load_summary()
#         self.load_chart()

#     # -------------------------------------------------
#     #              SUPABASE SUMMARY DATA
#     # -------------------------------------------------
#     def load_summary(self):
#         try:
#             # Total customers
#             r1 = supabase.table("customers").select("id", count="exact").execute()
#             self.totalCustomersCard.updateValue(str(r1.count or 0))

#             # Active cards
#             r2 = supabase.table("customers").select("id", count="exact").eq("is_active", True).execute()
#             self.activeCardsCard.updateValue(str(r2.count or 0))

#             # Total balance (SQL function)
#             r3 = supabase.rpc("get_total_balance").execute()
#             total_balance = r3.data if r3.data else 0
#             self.totalBalanceCard.updateValue(f"₹{total_balance:,.2f}")

#             # Today's transactions
#             today = date.today().isoformat()
#             r4 = supabase.table("transactions").select("id", count="exact").gte("timestamp", today).execute()
#             self.transactionsTodayCard.updateValue(str(r4.count or 0))

#         except Exception as e:
#             print("Dashboard summary error:", e)

#     # -------------------------------------------------
#     #           SUPABASE → LAST 7 DAY CHART
#     # -------------------------------------------------
#     def load_chart(self):
#         try:
#             start_date = date.today() - timedelta(days=6)
#             start_str = start_date.isoformat()

#             q = (
#                 supabase.table("transactions")
#                 .select("id, timestamp")
#                 .gte("timestamp", start_str)
#                 .order("timestamp", desc=False)   # <-- fixed
#                 .execute()
#             )

#             # Build buckets for last 7 days
#             days = [(start_date + timedelta(days=i)) for i in range(7)]
#             labels = [d.strftime("%d %b") for d in days]
#             counts = [0] * 7

#             for tx in q.data or []:
#                 ts = tx["timestamp"].split("T")[0]
#                 tx_date = date.fromisoformat(ts)

#                 if start_date <= tx_date <= date.today():
#                     index = (tx_date - start_date).days
#                     counts[index] += 1

#             # Map ticks: internal 0–6 → labels
#             ticks = list(zip(range(7), labels))

#             # Update chart
#             self.chart.updateData(ticks, counts)

#         except Exception as e:
#             print("Dashboard chart error:", e)

from PyQt6.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QFrame,
    QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt, QThreadPool
from PyQt6.QtGui import QColor

import pyqtgraph as pg
from datetime import date, timedelta

from core.supabase_client import supabase
from core.utils import Worker
from core.logger import logger


# -----------------------------------------------------
# INFO CARD
# -----------------------------------------------------
class InfoCard(QWidget):
    def __init__(self, title: str, value: str = "Loading..."):
        super().__init__()

        self.setObjectName("stat_card") # Targeted by QSS
        self.setMinimumHeight(130)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 20))
        self.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(12)

        self.titleLabel = QLabel(title)
        self.titleLabel.setObjectName("stat_title")

        self.valueLabel = QLabel(value)
        self.valueLabel.setObjectName("stat_value")

        layout.addWidget(self.titleLabel)
        layout.addWidget(self.valueLabel)
        layout.addStretch()

    def updateValue(self, value: str):
        self.valueLabel.setText(value)

    def setRefreshing(self):
        self.valueLabel.setText("...")


# -----------------------------------------------------
# 7 DAY TRANSACTION CHART
# -----------------------------------------------------
class SevenDayChart(QFrame):
    def __init__(self):
        super().__init__()

        self.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-radius: 16px;
            }
            QLabel#chartTitle {
                font-size: 18px;
                font-weight: 600;
                color: #0f172a;
            }
            QLabel#chartSubtitle {
                font-size: 14px;
                color: #64748b;
            }
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setYOffset(4)
        shadow.setColor(QColor(0, 0, 0, 25))
        self.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)

        # Header
        title = QLabel("Transaction Activity")
        title.setObjectName("chartTitle")

        subtitle = QLabel("Last 7 days overview")
        subtitle.setObjectName("chartSubtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(16)

        self.chart = pg.PlotWidget()
        self.chart.setBackground("#ffffff")
        self.chart.showGrid(x=True, y=True, alpha=0.15)
        self.chart.setMinimumHeight(280)

        axis_x = self.chart.getPlotItem().getAxis("bottom")
        axis_x.setPen(pg.mkPen("#e2e8f0"))
        axis_x.setTextPen(pg.mkPen("#64748b"))

        axis_y = self.chart.getPlotItem().getAxis("left")
        axis_y.setPen(pg.mkPen("#e2e8f0"))
        axis_y.setTextPen(pg.mkPen("#64748b"))

        layout.addWidget(self.chart)

    def updateData(self, dates, counts):
        self.chart.clear()

        if not counts or all(c == 0 for c in counts):
            return

        fill = pg.FillBetweenItem(
            pg.PlotDataItem(range(len(counts)), counts),
            pg.PlotDataItem(range(len(counts)), [0] * len(counts)),
            brush=pg.mkBrush(13, 148, 136, 60)
        )
        self.chart.addItem(fill)

        self.chart.plot(
            range(len(counts)),
            counts,
            pen=pg.mkPen("#0d9488", width=3),
            symbol="o",
            symbolSize=8,
            symbolBrush="#0d9488",
            symbolPen=pg.mkPen("#ffffff", width=2)
        )

        self.chart.getPlotItem().getAxis("bottom").setTicks([dates])


# -----------------------------------------------------
# DASHBOARD PAGE
# -----------------------------------------------------
class DashboardPage(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.threadpool = QThreadPool()
        self.buildUI()

    def buildUI(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(24)

        # Header
        title = QLabel("Dashboard")
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #0f172a;")

        subtitle = QLabel("Welcome back! Here's your overview.")
        subtitle.setStyleSheet("color: #64748b;")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        # Info cards
        cardsLayout = QHBoxLayout()
        cardsLayout.setSpacing(20)

        self.totalCustomersCard = InfoCard("Total Customers")
        self.activeCardsCard = InfoCard("Active Cards")
        self.totalBalanceCard = InfoCard("Total Balance")
        self.transactionsTodayCard = InfoCard("Transactions Today")

        cardsLayout.addWidget(self.totalCustomersCard)
        cardsLayout.addWidget(self.activeCardsCard)
        cardsLayout.addWidget(self.totalBalanceCard)
        cardsLayout.addWidget(self.transactionsTodayCard)

        layout.addLayout(cardsLayout)

        # Chart
        self.chart = SevenDayChart()
        layout.addWidget(self.chart)

        layout.addStretch()

    # Called from MainWindow every time page opens
    def refreshDashboard(self):
        # Set cards to refreshing state
        self.totalCustomersCard.setRefreshing()
        self.activeCardsCard.setRefreshing()
        self.totalBalanceCard.setRefreshing()
        self.transactionsTodayCard.setRefreshing()

        # Start background tasks
        summary_worker = Worker(self._fetch_summary_data)
        summary_worker.signals.result.connect(self._on_summary_loaded)
        summary_worker.signals.error.connect(lambda e: logger.error(f"Summary Load Error: {e}"))
        self.threadpool.start(summary_worker)

        chart_worker = Worker(self._fetch_chart_data)
        chart_worker.signals.result.connect(self._on_chart_loaded)
        chart_worker.signals.error.connect(lambda e: logger.error(f"Chart Load Error: {e}"))
        self.threadpool.start(chart_worker)

    # --- Background Data Fetchers ---
    def _fetch_summary_data(self):
        try:
            r1 = supabase.table("customers").select("id", count="exact").execute()
            r2 = supabase.table("customers").select("id", count="exact").eq("is_active", True).execute()
            r3 = supabase.rpc("get_total_balance").execute()
            today = date.today().isoformat()
            r4 = supabase.table("transactions").select("id", count="exact").gte("timestamp", today).execute()
            
            return {
                "total_customers": r1.count or 0,
                "active_cards": r2.count or 0,
                "total_balance": r3.data or 0,
                "transactions_today": r4.count or 0
            }
        except Exception as e:
            raise e

    def _fetch_chart_data(self):
        try:
            start_date = date.today() - timedelta(days=6)
            q = (
                supabase.table("transactions")
                .select("timestamp")
                .gte("timestamp", start_date.isoformat())
                .order("timestamp", desc=False)
                .execute()
            )
            return {"data": q.data, "start_date": start_date}
        except Exception as e:
            raise e

    # --- UI Update Callbacks ---
    def _on_summary_loaded(self, data):
        self.totalCustomersCard.updateValue(str(data["total_customers"]))
        self.activeCardsCard.updateValue(str(data["active_cards"]))
        self.totalBalanceCard.updateValue(f"₹{data['total_balance']:,.2f}")
        self.transactionsTodayCard.updateValue(str(data["transactions_today"]))

    def _on_chart_loaded(self, result):
        data = result["data"]
        start_date = result["start_date"]
        
        labels = [(start_date + timedelta(days=i)).strftime("%d %b") for i in range(7)]
        counts = [0] * 7

        for tx in data or []:
            tx_date = date.fromisoformat(tx["timestamp"].split("T")[0])
            index = (tx_date - start_date).days
            if 0 <= index < 7:
                counts[index] += 1

        ticks = list(zip(range(7), labels))
        self.chart.updateData(ticks, counts)
