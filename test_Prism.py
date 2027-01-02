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
    
def test_identifier():
    different_strings_dict = {}
    different_strings_dict['str'] = [f"user_{number}" for number in range(51)]
    
    df = pd.DataFrame(different_strings_dict)
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['str'] == 'identifier'
    
def test_temporal():
    date_str = {}
    date_str['date'] = [f"2027/01/{day}" for day in range(10,20)]    
    
    df = pd.DataFrame(date_str)
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['date'] == 'temporal'

def test_categorical_t_f():
    categorical_str = {}
    true_false = [True, False]
    categorical_str['true_false'] = true_false*20
    
    df = pd.DataFrame(categorical_str)
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['true_false'] == 'categorical'
    
def test_excluded_all_nan():
    excluded_values = {}
    excluded_values['NaN'] = [float('nan') for _ in range(21)]
    
    df = pd.DataFrame(excluded_values)
    analyzer = DatasetAnalyzer(df)
    result = analyzer.classify_columns()
    
    assert result['NaN'] == 'excluded_all_nan'
    
def test_custom_threshold():
    custom_dict = {}
    threshold = [1,2]
    custom_dict['threshold'] = threshold*10
    
    df = pd.DataFrame(custom_dict)
    analyzer = DatasetAnalyzer(df)
    analyzer_custom = DatasetAnalyzer(df, low_threshold=0.2)
    
    result = analyzer.classify_columns()
    result_custom = analyzer_custom.classify_columns()
    
    assert result['threshold'] == 'numeric_continuous'
    assert result_custom['threshold'] == 'categorical'