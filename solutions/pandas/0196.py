import pandas as pd

def delete_duplicate_emails(person: pd.DataFrame) -> None:
    """
    196. 删除重复的电子邮箱
    groupby + transform("min") 给每一行算出同邮箱的最小 id，
    id 不等于这个最小值的行就是重复行，用 drop(inplace=True) 直接从 person 里删掉。
    题目要求就地修改 person，不能返回新表；最终顺序无关紧要。
    """
    min_id = person.groupby("email")["id"].transform("min")
    person.drop(person.index[person["id"] != min_id], inplace=True)
