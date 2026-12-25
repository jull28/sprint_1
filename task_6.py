types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}
tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}

def dublicat_del(slovar):
    seen=[]
    for key, value in slovar.items():
        uniq_value=[]
        for task in value:
            if task not in seen:
                seen.append(task)
                uniq_value.append(task)
        slovar[key]=uniq_value
    return slovar

def tickets_by_type(types, tickets):
    dublicat_non=dublicat_del(tickets)
    
    tickets_by_type_dict={}
    
    for key, value in types.items():
        tickets_by_type_dict[value]=dublicat_non[key]


    return tickets_by_type_dict

print(tickets_by_type(types, tickets))
