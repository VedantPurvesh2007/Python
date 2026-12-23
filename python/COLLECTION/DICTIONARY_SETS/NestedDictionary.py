CLOTHING_BRANDS ={
    'NIKE':{'CGST':0.2,'SGST':0.2},
    'PUMA':{'CGST':0.1,'SGST':0.1}
}

print(CLOTHING_BRANDS)

# BASIC OPERATIONS.

# 1.TO ACCESS THE NESTED DICTIONARY

print(f"CLOTHING_BRANDS['NIKE']['CGST']: {CLOTHING_BRANDS['NIKE']['CGST']}")
#---------------------------------------------------------------------------------
#  ADDING A NEW BRAND..

CLOTHING_BRANDS.update({'ADIDAS':{'CGST':0.3,'SGST':0.3}})

'''
INVERSE WAY
CLOTHING_BRANDS['ADIDAS']={'CGST':0.3,'SGST':0.3}'''

print('ADDS A NEW BRAND.. -> ',CLOTHING_BRANDS)
#---------------------------------------------------------------------------------


# UPDATING AN EXISTING BRAND'S TAX..

CLOTHING_BRANDS['NIKE'].update({'CGST': 0.25, 'SGST': 0.25})

'''
INVERSE WAY
CLOTHING_BRANDS['NIKE']['CGST']=0.25
CLOTHING_BRANDS['NIKE']['SGST']=0.25 # TRY TO ALWAYS ALLOCATE ONE AT A TIME TO AVOID CONFUSIONA AND ERROR..
'''

print('UPDATES EXISTING TAX -> ',CLOTHING_BRANDS)
#---------------------------------------------------------------------------------

# GET METHOD

# print("RUHII:", Marks.get("RUHII", "NOT FOUND")) --> TO PERFORM 'GET METHOD; IN NESTED DICTIONARY  USE REFERENCE OF NORMAL DICTIONARY


print('USING get()')
print('NIKE:CGST ->',CLOTHING_BRANDS.get('NIKE','NOT FOUND').get('CGST'))
print('NIKE:SGST ->',CLOTHING_BRANDS.get('NIKE','NOT FOUND').get('SGST'))

# TO EXPLAIN THIS CLOTHING_BRANDS.get('NIKE','NOT FOUND').get('SGST') FIRST WE GET FIRST KEY -> ('NIKE) IF IT GET THEN WE TRY TO GET VALUE OF IT WITH
# SIMILAR WAY ('CGST')
#---------------------------------------------------------------------------------

# SET DEFAULT()
'''
KEY NOT EXIST
print(Marks.setdefault('Kaushal',100))  # OUTPUT: 95 (NEW KEY-VALUE PAIR ADDED) <-- USING THIS NORMAL DICTIONARY REFERENCE..
print(Marks)
'''
CLOTHING_BRANDS.setdefault('REEBOK',{'CGST':0.6,'SGST':0.6})

print('USING SETDEFAULT..')
print(CLOTHING_BRANDS)