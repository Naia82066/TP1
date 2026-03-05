import tkinter as tk
from ShuntingYardAlgo import tokenize,infixpostfix,evapostfix
def calculer():
    try:
        expression= entree.get()
        tokens=tokenize(expression)
        postfix=infixpostfix(tokens)
        resultat=evapostfix(postfix)
        postfix_text.delete("1.0",tk.END)
        postfix_text.insert(tk.END," ".join(postfix))

        resultat_text.delete("1.0",tk.END)
        resultat_text.insert(tk.END,(resultat))
        error_text.delete("1.0",tk.END)
    except Exception as e:
        error_text.delete("1.0",tk.END)
        error_text.insert(tk.END,str(e))

fenetre= tk.Tk()
fenetre.title("Yard Shunting Pro-V")#fen + titre
tk.Label(fenetre,text="entrez votre exppression à shunting yarder").pack()#mesage
entree=tk.Entry(fenetre,width=50)
entree.pack()
tk.Button(fenetre,text="Shunting Yarder(convertir)",command=calculer).pack()#boutton

tk.Label(fenetre,text="expression postfixée:").pack()
postfix_text=tk.Text(fenetre,height=3,width=50)
postfix_text.pack()

tk.Label(fenetre,text="Resultat").pack()
resultat_text=tk.Text(fenetre,height=3,width=50)
resultat_text.pack()

tk.Label(fenetre,text="Erreurs").pack()
error_text=tk.Text(fenetre,height=3,width=50)
error_text.pack()
fenetre.mainloop()


