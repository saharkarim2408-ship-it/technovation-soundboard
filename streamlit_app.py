import streamlit as st
def button_click(col):
    speechContainer.audio(speechArr[col], format= 'audio/mpeg')
st.title("SOUNDBOARD APP")
st.subheader(
    "Click on a person's name to hear a speech by that person"
)
names = ['martin luther king' ,'Kamala Harris', 'Brown jackson' ]
imgArr = ['assats/mlk.jpg', 'assats/kamalaharris.png' , 'assats/brownjackson.jpg']
speechArr=['assats/mlk.mp3', 'assats/kamala.mp3' , 'assats/brownjackson.mp3']
cols= st.columns(3)

for i in range(0, len(names)):
    cols[i].image(imgArr[i])
    cols[i].button(names[i], on_click=button_click, args=(i,), use_container_width=True)
speechContainer= st.container(border= True)
speechContainer.write("audio: ")