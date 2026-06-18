import pandas as pd
from analyzer.models import AnalysisData, Summary


HEADER_ROWS = 8


class NoiseParser:

    def __init__(self):
        self.spec = {}
        self.column_map = {}
        self.stations = []

    def parse(self, filepath):

        df = pd.read_csv(
            filepath,
            sep="\t",
            header=None,
            engine="python",
            dtype=str
        )

        df = df.fillna("")

        self._read_spec(df)

        self._build_column_map(df)

        data = self._read_data(df)

        summary = self._make_summary(data)

        return AnalysisData(
            dataframe=data,
            summary=summary,
            spec=self.spec,
            stations=self.stations,
            items=["T3","T4","T5","A0","A1","A2","R0"]
        )

    def _read_spec(self, df):

        lower = df.iloc[6]
        upper = df.iloc[7]

        item_row = df.iloc[1]

        for idx, item in enumerate(item_row):

            if item not in ["T3","T4","T5","A0","A1","A2","R0"]:
                continue

            self.spec[item] = {
                "LSL": lower[idx],
                "USL": upper[idx]
            }

    def _build_column_map(self, df):

        row1 = df.iloc[0]
        row2 = df.iloc[1]

        self.column_map = {}

        for idx in range(len(row2)):

            text = str(row2[idx])

            if text in [
                "Time",
                "Model",
                "Mode"
            ]:

                self.column_map[text] = idx

            elif text in [
                "T3",
                "T4",
                "T5",
                "A0",
                "A1",
                "A2",
                "R0"
            ]:

                if text not in self.column_map:
                    self.column_map[text] = idx

        self.column_map["Serial"] = 3

        self.column_map["Result"] = len(df.columns)-1

    def _read_data(self, df):

        data = df.iloc[8:].copy()

        data.columns = range(len(data.columns))

        return data.reset_index(drop=True)

    def _make_summary(self,data):

        mode_col=self.column_map["Mode"]

        serial_col=self.column_map["Serial"]

        result_col=self.column_map["Result"]

        step1=data[data.iloc[:,mode_col]=="Step1"]

        step2=data[data.iloc[:,mode_col]=="Step2"]

        ng=data[data.iloc[:,result_col]=="NG"]

        total=len(step1)

        serial=step1.iloc[:,serial_col].nunique()

        rate=0

        if total>0:

            rate=round(len(ng)/total*100,2)

        return Summary(

            total=total,

            serial=serial,

            step1=len(step1),

            step2=len(step2),

            ng=len(ng),

            ng_rate=rate

        )