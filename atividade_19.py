# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.
frutas = {
    "maçã" : float(4),
    "melancia" : float(5),
    "laranja" : float(2)

}
escolha = str(input("digite o nome de uma fruta que deseja(maçã, melancia ou laranja): ")).lower()
if escolha in frutas :
    print(f"o preço da {escolha} é R$ {frutas[escolha]:.2f}")
