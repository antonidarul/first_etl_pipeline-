from etl.extract import extract
from etl.transform import transform
from etl.load import load 

def main():
    data = extract()
    df1, df2 = transform(data)
    load(df1, df2)

if __name__ == "__main__":
    main()