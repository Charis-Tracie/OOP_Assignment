

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    def call(self, contact):
        return f"{self.model} is calling {contact}..."

    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        return f"{self.model} charged to {self.battery}%"

class GamingPhone(Smartphone):  # Inherited class
    def __init__(self, brand, model, storage, battery, gpu):
        super().__init__(brand, model, storage, battery)
        self.gpu = gpu

    def play_game(self, game):
        if self.battery < 10:
            return f"Not enough battery to play {game} 🎮"
        self.battery -= 10
        return f"Playing {game} on {self.model} with {self.gpu}. Battery left: {self.battery}%"

# Test code
if __name__ == "__main__":
    phone = Smartphone("Samsung", "S22", 128, 70)
    print(phone.call("Tracy"))
    print(phone.charge(20))

    gamer = GamingPhone("Asus", "ROG Phone 6", 256, 50, "Adreno 730")
    print(gamer.play_game("PUBG"))

