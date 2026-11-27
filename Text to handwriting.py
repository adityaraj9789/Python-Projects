import pywhatkit as pw
txt=input("""enter the Text to convert it in Handwriting
          ::""")
pw.text_to_handwriting(txt,"Handwriting.png",[0,0,255])
print('END')