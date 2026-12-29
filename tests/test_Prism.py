import pandas as pd
from Prism import DatasetAnalyzer

nums = {'numbers':[]}
numbers = [1,2]

def test_numeric_continuous():
    
    nums = {'numbers':[]}
    
    nums['numbers'] = [number for number in range(1500,1601)]
        
    df = pd.DataFrame(nums)
        
    
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['numbers'] == 'numeric_continuous'
    
def test_categorical():
    
    nums = {'numbers':[]}
    numbers = [1,2]
    
    nums['numbers'] = [num for num in numbers for _ in range(40)]
    df = pd.DataFrame(nums)
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['numbers'] == 'categorical'
    

# ripetere 1 e 2 almeno 40 volte