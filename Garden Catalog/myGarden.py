import requests

def cleanText(text, operations):
    data = {"text": text, "operations": operations}
    try:
        response = requests.post("http://localhost:5000/clean-text", json=data)
        response.raise_for_status()
        result = response.json()

        if 'cleaned_text' not in result:
            return text

        if isinstance(result['cleaned_text'], list):
            return result['cleaned_text'][0]
        return result['cleaned_text']
    except:
        return text

class Plant:
    def __init__(self, name, plantId):
        self.name = name
        self.id = plantId

    def __str__(self):
        return f"{self.name} | ID: {self.id}"
    
class GardenCatalog:
    def __init__(self):
        self.garden = [
        ]
    
    def printCatalog(self):
        if not self.garden:
            print("Your garden is empty")
            return

        print("\nHere is your current My Garden.")
        for plant in self.garden:
            print(plant)
        print('End of catalog\n')

    def _generateNewId(self):
        if not self.garden:
            return '1'
        
        existingId = [int(plant.id) for plant in self.garden]
        newId = max(existingId, default=0) + 1
        return str(newId)
    
    def helpPage(self):
        clearScreen()
        print("To add a plant go to the plant catalog and type A when prompted." \
        " Then enter the name of the plant you want to add or R to return to the catalog.")
        print("To delete a plant go to the plant catalog and type D when prompted. " \
        "Then enter the name or ID of the plant you want to delete or R to return to the catalog.")
        while True:
            leave = input("Type R to return to the home page: ")
            leaveClean = cleanText(leave, ["trim", "lower"])
            if leaveClean == 'r':
                return
            else:
                print("Invalid input. Please enter 'R'.\n")
    
    def addPlant(self):
        while True:
            print("Enter the plant name to add it to the catalog or R to return to the catalog.")
            name = input("Type name here: ")
            nameClean = cleanText(name, ["trim", "lower"])
            if nameClean == 'r':
                return
            
            plantId = self._generateNewId()
            new_plant = Plant(name, plantId)
            self.garden.append(new_plant)
            print(f"'{name}' has been added to your catlog with ID {plantId}.\n")
    def deletePlant(self):
        if not self.garden:
            print("No plants to delete. Your garden is empty.\n")
            input("Press Enter to return to the catalog...")
            return

        print("Enter the plant name or ID to delete it, enter R to return to the catalog.")
        deleteChoice = input("Input here: ")
        deleteClean = cleanText(deleteChoice, ["trim", "lower"])
        if deleteClean == 'r':
            return

        plantFound = None
        for plant in self.garden:
            plantNameClean = cleanText(plant.name, ["trim", "lower"])
            if plant.id == deleteChoice or plantNameClean == deleteClean:
                plantFound = plant
                break

        if not plantFound:
            print(f"No plant found with ID or name '{deleteChoice}'.\n")
            return

        while True:
            print(f"Are you sure you want to delete '{plantFound.name}'?\n"
                "Removing the plant will result in the loss of the plants data")
            confirm = input("Type 'Y' to delete or 'C' to cancel: ")
            confirmClean = cleanText(confirm, ["trim", "lower"])
            if confirmClean == 'y':
                self.garden.remove(plantFound)
                print(f"'{plantFound.name}' has been removed from your garden.\n")
                break
            elif confirmClean == 'c':
                print(f"Deletion of '{plantFound.name}' canceled.\n")
                break
            else:
                print("Invalid input. Please type 'Y' or 'C'.\n")

    def getPlantGuide(self):
        if not self.garden:
            print("Your garden catalog is empty. No plant guides available.\n")
            return
        
        while True:
            choice = input("Enter the plane name or ID to view its guide, or type R to return: ")
            choiceClean = cleanText(choice, ["trim", "lower"])
            if choiceClean == 'r':
                return
            
            plantFound = None
            for plant in self.garden:
                plantNameClean = cleanText(plant.name, ["trim", "lower"])
                if plant.id == choice or plantNameClean == choiceClean:
                    plantFound = plant
                    break

            if not plantFound:
                print(f"No plant found with ID or name '{choice}'.\n")
                continue

            try:
                response = requests.post(
                "http://localhost:3002/plant-link",
                json={"plant": plantFound.name},
                timeout=5
                )
                response.raise_for_status()
                data = response.json()
                if "url" in data:
                    print(f"Plant Guide for '{plantFound.name}': {data['url']}\n")
                else:
                    print(f"No guide found for '{plantFound.name}'.\n")
            except Exception as e:
                print(f"Failed to fetch plant guide: {e}\n")
            return
        
    def exportCatalog(self):
        if not self.garden:
            print("Your catalog is empty. Nothing to export.\n")
            return
        
        try:
            response = requests.post(
            "http://localhost:3001/export",
            json={"catalog": [{"name": plant.name, "id": plant.id} for plant in self.garden]},
            timeout=5
            )
            response.raise_for_status()
            data = response.json()
            if data.get("status") == "success":
                print("Catalog exported successfully!\n")
            else:
                print(f"Failed to export catalog: {data.get('message', 'Unknown error')}\n")
        except Exception as e:
            print(f"Error exporting catalog: {e}\n")

    def getWeather(self):
        locations = ["Corvallis, OR", "Portland, OR", "Seattle, WA", "San Francisco, CA", "New York, NY"]


        print("Available locations: ")
        for loc in locations:
            print(f"- {loc}")

        while True:
            choice = input("Enter a location from the list, or type R to return: ")
            choiceClean = cleanText(choice, ["trim", "lower"])
            if choiceClean == 'r':
                return

            matchedLocation = None
            for loc in locations:
                locClean = cleanText(loc, ["trim", "lower"])
                if locClean == choiceClean:
                    matchedLocation = loc
                    break

            if not matchedLocation:
                print("Invalid location. Please enter a location from the list.\n")
                continue

            try:
                response = requests.post(
                    "http://localhost:3003/forecast",
                    json={"city": matchedLocation},
                    timeout=5
                )
                response.raise_for_status()
                data = response.json()
                if "url" in data:
                    print(f"10-Day Forecast URL for {matchedLocation}: {data['url']}\n")
                else:
                    print(f"No weather data available for {matchedLocation}.\n")
            except Exception as e:
                print(f"Failed to fetch weather: {e}\n")
            return

def clearScreen():
    print("\033[H\033[J", end="")

def homePage(catalog):
    while True:
        print("\nMy Garden Home Page")
        print("Options:")
        print("H - Help Page")
        print("C - Catalog")
        print("W - Weather")
        print("Q - Quit")
        choice = input("Type your choice here: ")
        choiceClean = cleanText(choice, ["trim", "lower"])

        
        if choiceClean == 'h':
            clearScreen()
            catalog.helpPage()
            clearScreen()
        elif choiceClean == 'c':
            clearScreen()
            catalogMenu(catalog)
            clearScreen()
        elif choiceClean == 'w':
            clearScreen()
            catalog.getWeather()
            input("Press Enter to return to home page")
            clearScreen()
        elif choiceClean == 'q':
            print("Goodbye!")
            break
        else:
            print("Invalid input. Please enter H, C, or Q.\n")

def catalogMenu(catalog):
    while True:
        catalog.printCatalog()
        print("Catalog Options:")
        print("A - Add Plant")
        print("D - Delete Plant")
        print("G - Plant Guide")
        print("E - Export Catalog")
        print("R - Return to Home Page")
        choice = input("Type your choice here: ")
        choiceClean = cleanText(choice, ["trim", "lower"])

        if choiceClean == 'a':
            clearScreen()
            catalog.addPlant()
            clearScreen()
        elif choiceClean == 'd':
            clearScreen()
            catalog.deletePlant()
            clearScreen()
        elif choiceClean == 'g':
            clearScreen()
            catalog.getPlantGuide()
            input("Press Enter to return to catalog")
            clearScreen()
        elif choiceClean == 'e':
            clearScreen()
            catalog.exportCatalog()
            input("Press Enter to return to catalog")
            clearScreen()
        elif choiceClean == 'r':
            return 
        else:
            print("Invalid input. Please enter A, D, G, E, or R.\n")

def main():
    clearScreen()
    print("Welcome to My Garden!\nKeep track of your plants in your garden with My"
    "Garden. Add a plant to your garden, you can add it in My Garden as well. A plant dies"
    " and you can remove it from your My Garden.")

    while True:
        choice = input("Type 'Y' to move to the home page: ")
        choiceClean = cleanText(choice, ["trim", "lower"])
        if choiceClean == 'y':
            clearScreen()
            break
        else:
            print("Invalid input. Please input 'Y'\n")
    
    catalog = GardenCatalog()
    homePage(catalog)
    

if __name__ == "__main__":
    main()