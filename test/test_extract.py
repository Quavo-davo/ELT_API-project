from src.extract import get_data

day = 'daily'
types ='temperature_2m_max'
hw = 'auto'
def test_get_data():
    result = get_data(day,types,hw)
    
    assert result != None, 'No data found'
    assert isinstance(result, dict), 'Not a Dictonary'
    assert bool(result), 'Its empty'
