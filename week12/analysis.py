import pandas as pd


def 정제(df):
    # 원본을 바꾸지 않도록 복사본에서 작업한다.
    결과 = df.copy()
    print("시작:", len(결과))

    # 1. 점수가 비어 있는 행을 제거한다.
    결과 = 결과.dropna(subset=["점수"])
    print("빈칸 제거 후:", len(결과))

    # 2. 모든 열이 같은 행은 첫 번째 행만 남긴다.
    결과 = 결과.drop_duplicates()
    print("중복 제거 후:", len(결과))

    # 3. 반과 과목의 앞뒤 공백을 제거한다.
    결과["반"] = 결과["반"].str.strip()
    결과["과목"] = 결과["과목"].str.strip()
    print("공백 정리 후:", len(결과))

    # 4. 0점부터 100점까지의 행만 남긴다. 0점과 100점도 포함한다.
    결과 = 결과[결과["점수"].between(0, 100)]
    print("범위 밖 제거 후:", len(결과))

    return 결과

def 반별평균(df):
    return df.groupby("반")["점수"].mean()

if __name__ == "__main__":
    원본 = pd.read_csv("scores_2026.csv", dtype={"학번": str})
    정제본 = 정제(원본)

    print("정제 후 반:", sorted(정제본["반"].unique()))
    print("정제 후 과목:", sorted(정제본["과목"].unique()))
    수학 = 정제본.loc[정제본["과목"] == "수학"]
    print("B. 수학만 남긴 행 수:", len(수학))
    print("\n[C-1] 반별 평균 점수\n", 정제본.groupby("반")["점수"].mean().round(2))
    print("\n[C-2] 과목별·반별 평균 점수\n", 정제본.groupby(["과목", "반"])["점수"].mean().round(2))
    print("\n[D] 반별 통계\n", 정제본.groupby("반")["점수"].agg(개수="count", 평균="mean", 중앙값="median", 최댓값="max").round(2))
