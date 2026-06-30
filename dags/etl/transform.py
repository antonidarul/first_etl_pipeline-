import pandas as pd 


def transform(data):
    
  
    # duplikat columns
    data['negara'] = data['country']
    data['tahun'] = data['year']


    # converting

    pd.set_option('display.float_format', lambda x: '%.2f' % x)

    #idr kurs
    idr_kurs = 17852.0

    data['gdp_nominal_idr'] = data['gdp_nominal'] * 1_000_000_000 * idr_kurs
    data['gdp_per_capita_idr'] = data['gdp_per_capita_nominal'] * 1_000_000_000 * idr_kurs
    data['gdp_ppp_idr'] = data['gdp_ppp'] * 1_000_000_000 * idr_kurs
    data['gdp_per_capita_ppp_idr'] = data['gdp_per_capita_ppp'] * 1_000_000_000 * idr_kurs
    data['gdp_ppp_share_idr'] = data['gdp_ppp_share'] * 1_000_000_000 * idr_kurs

    
    usd_version = [
        'country', 'year', 'gdp_growth', 'gdp_nominal',
       'gdp_per_capita_nominal', 'gdp_ppp', 'gdp_per_capita_ppp',
       'gdp_ppp_share'
    ]

    df1 = data[usd_version].copy()

    idr_version = [
       'negara', 'tahun', 'gdp_nominal_idr',
       'gdp_per_capita_idr', 'gdp_ppp_idr', 'gdp_per_capita_ppp_idr',
       'gdp_ppp_share_idr'
    ]
    df2 = data[idr_version].copy()

    
    df1.to_csv("datagdp_usd.csv", index=False)
    df2.to_csv("dataidr_gdp.csv", index=False, sep=';', float_format='%.2f')
    return df1, df2

