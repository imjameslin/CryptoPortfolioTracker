#Crypto Portfolio Tracker

import requests, json, time, os

def main():
    is_running = True
    while is_running:
        os.system('cls' if os.name == 'nt' else 'clear')
        display_portfolio()
        choice = input("---------------------\n" \
                       "Q to quit or Enter to refresh (30 second cooldown):")
        if choice.lower() == "q":
            is_running = False
        else:
            time.sleep(30)
        
    
def load_portfolio():
    with open("portfolio.json", "r") as file:
        data = json.load(file)
    return data

def display_portfolio():
    print("------------------------\n" \
          "Crypto Portfolio Tracker\n")
    portfolio = load_portfolio()
    for coin, amount in portfolio.items():
        coin_price = get_current_price(coin) * amount
        print(amount, coin.capitalize(), f"coins = {coin_price:.2f} USD")

def get_current_price(coin):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd"
    response = requests.get(url)
    data = response.json()
    return data[coin]["usd"]


if __name__ == "__main__":
    main()       