meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "SLM": "Selam",
            "AFK":"Şu an klavye başında değilim",
            "HG":"Hoşgeldin",
            "APK":"android uygulama dosyası",
            
            }

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ").upper()#.lower()

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    # Kelime eşleşmiyorsa ne yapmalıyız?
    print("Bu kelime henüz sözlüğümüzde yer almıyor")
