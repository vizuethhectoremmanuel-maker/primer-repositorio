meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "EZZ": "Se usa para decir que algo es muy facil",
            "CREEPY": "Se usa para decir que algo es aterrador"
           }


word = input ("Escribe una palabra moderna que no entiendas (¡Utiliza Mayusculas!): ")

if word in meme_dict.keys():
  print(meme_dict[word])

else:
  print("Todavia no tenemos esa palabra... Pero estamos trabajando en ella. ")
