import pandas as pd

def rising_temperature(weather: pd.DataFrame) -> pd.DataFrame:
    """
    197. 上升的温度
    把每条记录的日期 +1 天作为"它是哪一天的昨天"，再按日期和原表 merge，
    就把每一天和它真正的昨天配成一行；日期不连续时没有昨天的那天自然配不上。
    不能用 shift 取上一行——上一行不一定是昨天。
    recordDate 先转成 datetime，兼容判题传入字符串或日期两种类型。
    """
    w = weather.assign(recordDate=pd.to_datetime(weather["recordDate"]))
    prev = w.assign(recordDate=w["recordDate"] + pd.Timedelta(days=1))
    merged = w.merge(prev, on="recordDate", suffixes=("", "_prev"))
    return merged.loc[merged["temperature"] > merged["temperature_prev"], ["id"]]
