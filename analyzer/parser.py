import pandas as pd


def analyze_file(filepath):
    """
    장비 Raw Data 분석
    """

    # Raw Data 읽기
    df = pd.read_excel(filepath, header=None)

    # -------------------------
    # 실제 데이터 시작 위치
    # -------------------------
    DATA_START_ROW = 8   # 엑셀 9행

    data = df.iloc[DATA_START_ROW:].reset_index(drop=True)

    # 빈 행 제거
    data = data.dropna(how="all")

    total_count = len(data)

    # -------------------------
    # Result 컬럼 찾기
    # -------------------------
    result_col = None

    for col in df.columns:

        value = str(df.iloc[DATA_START_ROW - 1, col])

        if "Result" in value:
            result_col = col
            break

    ng_count = 0

    if result_col is not None:

        result = data.iloc[:, result_col].astype(str)

        ng_count = result.str.upper().str.contains("NG").sum()

    ng_rate = 0

    if total_count > 0:
        ng_rate = round((ng_count / total_count) * 100, 2)

    return {
        "total": total_count,
        "ng": ng_count,
        "rate": f"{ng_rate:.2f}%"
    }