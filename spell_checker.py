# importing the required library

from spellchecker import SpellChecker

# creting the app class
class SpellCheckerApp:
    def __init__(self):
        self.spell = SpellChecker()

    def correct_text(self,text):
        words = text.split() 
        corrected_words=[]

        for word in words:
            corrected_word =self.spell.correction(word)

            if corrected_word is None:
                corrected_word = word.lower()
            
            if corrected_word != word.lower():
                print(f'correcting "{word}" to "{corrected_word}"')

            corrected_words.append(corrected_word)

        # returning the corrected text
        return ' '.join(corrected_words)
    
    # running the app
    def run(self):
        print("\n---Spell Checker---")
        while True:
            text = input("enter text to check (or type 'exit' to quit): ")

            if text.lower() == 'exit':
                print('closing the program...')
                break

            corrected_text = self.correct_text(text)
            print(f'Corrected Text :{corrected_text}')

# running the main program
if __name__ =="__main__":
    SpellCheckerApp().run()