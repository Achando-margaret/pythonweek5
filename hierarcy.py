# ==============================================
# ASSIGNMENT 1: DESIGN YOUR OWN CLASS! 🏗️
# Smartphone Class with Inheritance
# ==============================================

class Smartphone:
    """Base class representing a smartphone"""
    
    def __init__(self, brand, model, storage, color, price):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.color = color
        self.price = price
        self._battery_level = 100  # Encapsulated attribute
        self.is_powered_on = False
    
    def power_on(self):
        """Power on the smartphone"""
        if not self.is_powered_on:
            self.is_powered_on = True
            return f"{self.brand} {self.model} is now powered on! 📱"
        return "Phone is already on!"
    
    def power_off(self):
        """Power off the smartphone"""
        if self.is_powered_on:
            self.is_powered_on = False
            return f"{self.brand} {self.model} is now powered off! 🔌"
        return "Phone is already off!"
    
    def make_call(self, number):
        """Make a phone call"""
        if self.is_powered_on and self._battery_level > 5:
            self._battery_level -= 5
            return f"📞 Calling {number}..."
        return "Cannot make call. Check power or battery!"
    
    def send_message(self, number, message):
        """Send a text message"""
        if self.is_powered_on and self._battery_level > 2:
            self._battery_level -= 2
            return f"📨 Message to {number}: {message}"
        return "Cannot send message. Check power or battery!"
    
    def charge_battery(self):
        """Charge the smartphone battery"""
        self._battery_level = 100
        return "🔋 Battery fully charged!"
    
    # Encapsulation: Getter for battery level
    def get_battery_level(self):
        return f"Battery: {self._battery_level}%"
    
    def __str__(self):
        return f"{self.brand} {self.model} | {self.color} | {self.storage}GB | ${self.price}"

class GamingPhone(Smartphone):
    """Smartphone specialized for gaming"""
    
    def __init__(self, brand, model, storage, color, price, ram, gpu):
        super().__init__(brand, model, storage, color, price)
        self.ram = ram  # in GB
        self.gpu = gpu
        self._game_library = []  # Private attribute
    
    def play_game(self, game_name):
        """Play a game on the phone"""
        if self.is_powered_on and self._battery_level > 15:
            self._battery_level -= 15
            if game_name not in self._game_library:
                self._game_library.append(game_name)
            return f"🎮 Playing {game_name} on {self.gpu}!"
        return "Cannot play game. Check power or battery!"
    
    def get_game_library(self):
        """Get list of games in library"""
        return f"Games: {', '.join(self._game_library)}" if self._game_library else "No games installed"
    
    # Method overriding with additional functionality
    def __str__(self):
        base_info = super().__str__()
        return f"{base_info} | {self.ram}GB RAM | {self.gpu}"

class CameraPhone(Smartphone):
    """Smartphone specialized for photography"""
    
    def __init__(self, brand, model, storage, color, price, camera_mp, zoom_level):
        super().__init__(brand, model, storage, color, price)
        self.camera_mp = camera_mp  # megapixels
        self.zoom_level = zoom_level  # optical zoom
        self._photo_gallery = []  # Private attribute
    
    def take_photo(self, subject):
        """Take a photo with the phone"""
        if self.is_powered_on and self._battery_level > 8:
            self._battery_level -= 8
            photo_name = f"{subject}_{len(self._photo_gallery) + 1}.jpg"
            self._photo_gallery.append(photo_name)
            return f"📸 Took photo of {subject} with {self.camera_mp}MP camera!"
        return "Cannot take photo. Check power or battery!"
    
    def view_gallery(self):
        """View all photos in gallery"""
        return f"Photos: {len(self._photo_gallery)} items" if self._photo_gallery else "No photos taken"
    
    # Method overriding with additional functionality
    def __str__(self):
        base_info = super().__str__()
        return f"{base_info} | {self.camera_mp}MP Camera | {self.zoom_level}x Zoom"

# Demonstration function
def demonstrate_smartphones():
    """Demonstrate the smartphone classes"""
    print("📱 ASSIGNMENT 1: SMARTPHONE CLASS DEMONSTRATION")
    print("=" * 55)
    
    # Create different types of smartphones
    basic_phone = Smartphone("Samsung", "Galaxy A54", 128, "Black", 399)
    gaming_phone = GamingPhone("ASUS", "ROG Phone", 512, "Red", 999, 16, "Adreno 660")
    camera_phone = CameraPhone("Google", "Pixel 8", 256, "White", 799, 50, 5)
    
    phones = [basic_phone, gaming_phone, camera_phone]
    
    for phone in phones:
        print(f"\n{phone}")
        print(phone.power_on())
        
        # Demonstrate unique abilities based on class
        if isinstance(phone, GamingPhone):
            print(phone.play_game("Genshin Impact"))
            print(phone.play_game("Call of Duty Mobile"))
            print(phone.get_game_library())
        elif isinstance(phone, CameraPhone):
            print(phone.take_photo("Sunset"))
            print(phone.take_photo("Mountains"))
            print(phone.view_gallery())
        
        # Common methods
        print(phone.make_call("555-1234"))
        print(phone.send_message("555-5678", "Hello!"))
        print(phone.get_battery_level())
        print(phone.charge_battery())
        print(phone.power_off())
        print("-" * 50)

# Run the demonstration
if __name__ == "__main__":
    demonstrate_smartphones()