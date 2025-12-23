Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import pandas as pd
satty=pd.read_excel(r'E:\Data SC files\excel File\15_All_Countries_.xlsx')
satty
       CountryName CountryCode  BirthRate  InternetUsers          IncomeGroup
0            Aruba         ABW      31.30           3.43  Upper middle income
1      Afghanistan         AFG      16.31          14.54           Low income
2           Angola         AGO      32.71          87.54           Low income
3         Anguilla         AIA      29.44           4.08           Low income
4    Åland Islands         ALA      15.31          50.02           Low income
..             ...         ...        ...            ...                  ...
244          Samoa         WSM      19.53          68.29  Upper middle income
245          Yemen         YEM      32.18          39.84           Low income
246   South Africa         ZAF      24.28          31.51  Upper middle income
247         Zambia         ZMB      11.41          75.94           Low income
248       Zimbabwe         ZWE      31.99          53.63          High income

[249 rows x 5 columns]
satty.column
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    satty.column
  File "C:\Users\satya\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\site-packages\pandas\core\generic.py", line 5989, in __getattr__
    return object.__getattribute__(self, name)
AttributeError: 'DataFrame' object has no attribute 'column'. Did you mean: 'columns'?
satty.columns
Index(['CountryName', 'CountryCode', 'BirthRate', 'InternetUsers',
       'IncomeGroup'],
      dtype='object')
satty.head()
     CountryName CountryCode  BirthRate  InternetUsers          IncomeGroup
0          Aruba         ABW      31.30           3.43  Upper middle income
1    Afghanistan         AFG      16.31          14.54           Low income
2         Angola         AGO      32.71          87.54           Low income
3       Anguilla         AIA      29.44           4.08           Low income
4  Åland Islands         ALA      15.31          50.02           Low income
satty.heas(2)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    satty.heas(2)
  File "C:\Users\satya\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\site-packages\pandas\core\generic.py", line 5989, in __getattr__
    return object.__getattribute__(self, name)
AttributeError: 'DataFrame' object has no attribute 'heas'. Did you mean: 'head'?
satty.head(2)
   CountryName CountryCode  BirthRate  InternetUsers          IncomeGroup
0        Aruba         ABW      31.30           3.43  Upper middle income
1  Afghanistan         AFG      16.31          14.54           Low income
1  Afghanistan         AFG      16.31          14.54           Low income
SyntaxError: invalid syntax



satty.info()
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 249 entries, 0 to 248
Data columns (total 5 columns):
 #   Column         Non-Null Count  Dtype  
---  ------         --------------  -----  
 0   CountryName    249 non-null    object 
 1   CountryCode    249 non-null    object 
 2   BirthRate      249 non-null    float64
 3   InternetUsers  249 non-null    float64
 4   IncomeGroup    249 non-null    object 
dtypes: float64(2), object(3)
memory usage: 9.9+ KB
satty.InternetUsers <2
0      False
1      False
2      False
3      False
4      False
       ...  
244    False
245    False
246    False
247    False
248    False
Name: InternetUsers, Length: 249, dtype: bool
satty.internetUsers>2
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    satty.internetUsers>2
  File "C:\Users\satya\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\site-packages\pandas\core\generic.py", line 5989, in __getattr__
    return object.__getattribute__(self, name)
AttributeError: 'DataFrame' object has no attribute 'internetUsers'. Did you mean: 'InternetUsers'?
satty.InternetUsers>2
0      True
1      True
2      True
3      True
4      True
       ... 
244    True
245    True
246    True
247    True
248    True
Name: InternetUsers, Length: 249, dtype: bool
filter=satty.Internetusers <2
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    filter=satty.Internetusers <2
  File "C:\Users\satya\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\site-packages\pandas\core\generic.py", line 5989, in __getattr__
    return object.__getattribute__(self, name)
AttributeError: 'DataFrame' object has no attribute 'Internetusers'. Did you mean: 'InternetUsers'?
filter=satty.InternetUsers <2
filter
0      False
1      False
2      False
3      False
4      False
       ...  
244    False
245    False
246    False
247    False
248    False
Name: InternetUsers, Length: 249, dtype: bool
satty[filter]
Empty DataFrame
Columns: [CountryName, CountryCode, BirthRate, InternetUsers, IncomeGroup]
Index: []
len(satty[filter])
0
satty.BirthRate>40
0      False
1      False
2      False
3      False
4      False
       ...  
244    False
245    False
246    False
247    False
248    False
Name: BirthRate, Length: 249, dtype: bool
filter2=satty.BirthRate>40
filter2
0      False
1      False
2      False
3      False
4      False
       ...  
244    False
245    False
246    False
247    False
248    False
Name: BirthRate, Length: 249, dtype: bool
satty(filter2)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    satty(filter2)
TypeError: 'DataFrame' object is not callable
satty[filter2]
                               CountryName  ...          IncomeGroup
36                           Bouvet Island  ...           Low income
37                                Botswana  ...  Lower middle income
40                 Cocos (Keeling) Islands  ...  Upper middle income
43                                   China  ...  Lower middle income
46   Congo, The Democratic Republic of the  ...  Lower middle income
65                                 Ecuador  ...  Lower middle income
69                                   Spain  ...  Upper middle income
79                          United Kingdom  ...  Upper middle income
85                              Guadeloupe  ...  Lower middle income
89                                  Greece  ...           Low income
90                                 Grenada  ...  Lower middle income
101                                Hungary  ...           Low income
102                              Indonesia  ...  Lower middle income
104                                  India  ...  Lower middle income
106                                Ireland  ...  Upper middle income
115                                  Japan  ...  Upper middle income
139                   Moldova, Republic of  ...           Low income
143                       Marshall Islands  ...          High income
161                                  Niger  ...          High income
207                               Suriname  ...  Upper middle income
210                                 Sweden  ...  Lower middle income
212              Sint Maarten (Dutch part)  ...          High income
223                                  Tonga  ...  Lower middle income
229           Tanzania, United Republic of  ...  Lower middle income
231                                Ukraine  ...           Low income
238      Venezuela, Bolivarian Republic of  ...  Upper middle income
242                                Vanuatu  ...          High income

[27 rows x 5 columns]
len[filter2]
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    len[filter2]
TypeError: 'builtin_function_or_method' object is not subscriptable
TypeError: 'builtin_function_or_method' object is not subscriptable
SyntaxError: invalid syntax

len(filter2)
249
filter&filter2
0      False
1      False
2      False
3      False
4      False
       ...  
244    False
245    False
246    False
247    False
248    False
Length: 249, dtype: bool
satty[filter&filter2]
Empty DataFrame
Columns: [CountryName, CountryCode, BirthRate, InternetUsers, IncomeGroup]
Index: []
len(satty[filter])
0

satty[filter & filter2]
Empty DataFrame
Columns: [CountryName, CountryCode, BirthRate, InternetUsers, IncomeGroup]
Index: []
filter1 =satty.Internetusers <2
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    filter1 =satty.Internetusers <2
  File "C:\Users\satya\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.11_qbz5n2kfra8p0\LocalCache\local-packages\Python311\site-packages\pandas\core\generic.py", line 5989, in __getattr__
    return object.__getattribute__(self, name)
AttributeError: 'DataFrame' object has no attribute 'Internetusers'. Did you mean: 'InternetUsers'?
filter1 =satty.InternetUsers <2
satty[filter1 & filter2]
Empty DataFrame
Columns: [CountryName, CountryCode, BirthRate, InternetUsers, IncomeGroup]
Index: []

satty[(satty.BirthRate>40)& (satty.InternetUsers<2)]
Empty DataFrame
Columns: [CountryName, CountryCode, BirthRate, InternetUsers, IncomeGroup]
Index: []
satty.BirthRate[satty.IncomeGroup=='High income']
5      28.33
7      35.83
11     34.73
15     39.50
24     15.08
26     35.39
31     21.62
45     17.07
53      9.69
54     15.14
55     16.23
56     14.24
60     16.45
61     12.33
62     16.49
70     23.07
96     31.21
103    32.34
109    21.54
110    15.45
112    15.47
125    28.07
134    12.60
135    30.23
137    34.30
140    36.58
143    43.10
151    33.84
154    39.56
156    35.63
158    25.55
159     8.10
161    44.27
163    31.42
165    15.04
166    17.57
177    28.88
185    23.47
187    30.40
190    17.60
196    10.25
197    28.10
200    18.64
212    40.16
218    10.24
220    36.48
221    18.30
226    22.52
234    33.59
235    23.63
241    13.90
242    43.82
248    31.99
Name: BirthRate, dtype: float64
>>> satty.IncomeGroup.unique()
array(['Upper middle income', 'Low income', 'High income',
       'Lower middle income'], dtype=object)
>>> satty.IncomeGroup.nunique()
4
>>>                   #Introduction to Seaborn:-
