from dataclasses import dataclass, field
import pandas as pd


@dataclass
class Summary:

    total: int = 0
    serial: int = 0
    step1: int = 0
    step2: int = 0
    ng: int = 0
    ng_rate: float = 0.0


@dataclass
class AnalysisData:

    dataframe: pd.DataFrame

    summary: Summary

    spec: dict = field(default_factory=dict)

    stations: list = field(default_factory=list)

    items: list = field(default_factory=list)

    ng_list: pd.DataFrame = field(default_factory=pd.DataFrame)