def shuntingyard(InfixNotation:list)->list:
    force={'+':1,'-':1,'*':2,'/':2}#hiérarchie des operations
    output=[]
    opstack=[]
    for token in InfixNotation.split():
        if token in force:#si cest un opéateur
                
            while len(opstack)>0:
                op=opstack[-1]  
                if force[token]>force[op]:
                    break
                opstack.pop()
                output.append(op)
            opstack.append(token)
        else:
            output.append(token)#sinon si cest un nombre,mettre dans output