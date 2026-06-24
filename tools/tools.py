
tools = [{
    'type': 'function',
    'function': {
        'name': 'current_time',
        'description': 'Возвращает текущее время',
        'parameters': {
            'type': 'object',
            'properties': {}
        }
    }
},
    {
        'type': 'function',
        'function': {
            'name': 'flip_coin',
            'description': 'Подбрасывает монетку. Вызывай ТОЛЬКО когда пользователь явно просит подбросить монетку или сделать случайный выбор между двумя вариантами. НЕ вызывай при обычном приветствии или разговоре.',
            'parameters': {
                'type': 'object',
                'properties': {}
            }
        }
    },
    {
        'type': 'function',
        'function': {
            'name': 'roll_dice',
            'description': 'Возвращает случайную грань кубика',
            'parameters': {
                'type': 'object',
                'properties': {
                    'sides': {
                        'type': 'integer',
                        'description': 'Количество гране кубика, например 5'
                    }
                }
                },
                'required': ['sides']
        }
},
    {
        'type': 'function',
        'function': {
            'name': 'get_weather',
            'description': 'Возвращает погоду запрошенного города',
            'parameters': {
                'type': 'object',
                'properties': {
                    'city': {
                        'type': 'string',
                        'description': 'Город указанный пользователем'
                    }
                }
            },
        'required': ['city']
        }
    },
    {
        'type': 'function',
        'function': {
            'name': 'current_day',
            'description': 'Возвращает текущий день',
            'parameters': {
                'type': 'object',
                'properties': {}
            }
        }
    },
]
