import requests

def get_defintition(word):
    try:
        api_url = "https://api.dictionaryapi.dev/api/v2/entries/en/" + word
        response = requests.get(api_url)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.HTTPError as err:
        print("Error: could not find defintaion for that word.")
        return None
   
def print_definition(definitions):
    for j in definitions:
        print(f"Part of Speech: {j}")
        for k in range(len(definitions[j])):
            print(f"  {k+1}. {definitions[j][k]}")
        print("")
   
word = input("Enter a word to define: ") 
data = get_defintition(word)
organised_definitions = {}

if data:
    for i in range(len(data)):
        for meaning in data[i]["meanings"]:
            part_of_speech = meaning["partOfSpeech"]
            definitions = []
            for definition in meaning["definitions"]:
                definitions.append(definition["definition"])
            if i > 0:
                definitions = organised_definitions[part_of_speech] + definitions
            organised_definitions.update({part_of_speech:definitions})
    print(f"---\nDefinition for '{word}':\n---")
    print_definition(organised_definitions)      
