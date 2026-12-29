import pandas as pd
from Prism import DatasetAnalyzer

def test_numeric_continuous():
    
    nums = {}
    
    nums['numbers'] = [number for number in range(1500,1601)]
        
    df = pd.DataFrame(nums)
        
    
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['numbers'] == 'numeric_continuous'
    
def test_categorical():
    
    nums = {}
    numbers = [1,2]
    
    nums['numbers'] = [num for num in numbers for _ in range(40)]
    df = pd.DataFrame(nums)
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['numbers'] == 'categorical'
    
def test_categorical_strings():
    categorical_strs = {}
    strings = ['bianco', 'verde', 'blu']
    
    categorical_strs['strings'] = strings*20
    
    df = pd.DataFrame(categorical_strs)
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['strings'] == 'categorical'
    

# ripetere 1 e 2 almeno 40 volte