Python 3.14.0 (v3.14.0:ebf955df7a8, Oct  7 2025, 08:20:14) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.

Warning (from warnings module):
  File "/Users/macbook/Desktop/Pharmaceutical Inventory Expiry Predictor.py", line 37
    print("safe_stock"[["Product_Name","Expiry_Date","Days_Until_Expiry",
SyntaxWarning: str indices must be integers or slices, not list; perhaps you missed a comma?
>>> 
= RESTART: /Users/macbook/Desktop/Pharmaceutical Inventory Expiry Predictor.py =
---Critical Expiry Alert---
               Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity
2               Paracetamol  2026-08-30                  2             200
3  Ciprofloxacin(Anibiotic)  2026-09-02                  5              35
----Near Expiry Alert----
              Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity
0  Amoxicillin(Antibiotic)  2026-09-15                 18              50
----Safe Stock----
---Low Stock Alert---
['Product_ID', 'Product_Name', 'Batch_Number', 'Expiry_Date', 'Stock_Quantity', 'Days_Until_Expiry', 'Expiry_Status']
Traceback (most recent call last):
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/indexes/base.py", line 3812, in get_loc
    return self._engine.get_loc(casted_key)
  File "pandas/_libs/index.pyx", line 167, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/index.pyx", line 196, in pandas._libs.index.IndexEngine.get_loc
  File "pandas/_libs/hashtable_class_helper.pxi", line 7088, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas/_libs/hashtable_class_helper.pxi", line 7096, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 'Stock-Quantity'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/Users/macbook/Desktop/Pharmaceutical Inventory Expiry Predictor.py", line 36, in <module>
    print(df[df["Stock-Quantity"]<50])
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/frame.py", line 4113, in __getitem__
    indexer = self.columns.get_loc(key)
  File "/Library/Frameworks/Python.framework/Versions/3.14/lib/python3.14/site-packages/pandas/core/indexes/base.py", line 3819, in get_loc
    raise KeyError(key) from err
KeyError: 'Stock-Quantity'

= RESTART: /Users/macbook/Desktop/Pharmaceutical Inventory Expiry Predictor.py =
---Critical Expiry Alert---
               Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity
2               Paracetamol  2026-08-30                  2             200
3  Ciprofloxacin(Anibiotic)  2026-09-02                  5              35
----Near Expiry Alert----
              Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity
0  Amoxicillin(Antibiotic)  2026-09-15                 18              50
----Safe Stock----
---Low Stock Alert---
['Product_ID', 'Product_Name', 'Batch_Number', 'Expiry_Date', 'Stock_Quantity', 'Days_Until_Expiry', 'Expiry_Status']
  Product_ID              Product_Name  ... Days_Until_Expiry    Expiry_Status
3       P004  Ciprofloxacin(Anibiotic)  ...                 5  Critical Expiry

[1 rows x 7 columns]
Traceback (most recent call last):
  File "/Users/macbook/Desktop/Pharmaceutical Inventory Expiry Predictor.py", line 37, in <module>
    print("safe_stock"[["Product_Name","Expiry_Date","Days_Until_Expiry",
TypeError: string indices must be integers, not 'list'
>>> 
= RESTART: /Users/macbook/Desktop/Pharmaceutical Inventory Expiry Predictor.py =
---Critical Expiry Alert---
               Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity
2               Paracetamol  2026-08-30                  2             200
3  Ciprofloxacin(Anibiotic)  2026-09-02                  5              35
----Near Expiry Alert----
              Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity
0  Amoxicillin(Antibiotic)  2026-09-15                 18              50
----Safe Stock----
---Low Stock Alert---
['Product_ID', 'Product_Name', 'Batch_Number', 'Expiry_Date', 'Stock_Quantity', 'Days_Until_Expiry', 'Expiry_Status']
  Product_ID              Product_Name  ... Days_Until_Expiry    Expiry_Status
3       P004  Ciprofloxacin(Anibiotic)  ...                 5  Critical Expiry

[1 rows x 7 columns]
               Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity
1  Azithromycin(Antibiotic)  2026-11-20                 84             120
4                 Vitamin C  2027-05-10                255              90
---- Final Inventory Status---
            Product_Name Expiry_Date  Days_Until_Expiry  Stock_Quantity   Expiry_Status
 Amoxicillin(Antibiotic)  2026-09-15                 18              50     Near Expiry
Azithromycin(Antibiotic)  2026-11-20                 84             120      Safe Stock
             Paracetamol  2026-08-30                  2             200 Critical Expiry
Ciprofloxacin(Anibiotic)  2026-09-02                  5              35 Critical Expiry
               Vitamin C  2027-05-10                255              90      Safe Stock
