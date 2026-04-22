import streamlit as st
st.title("Web Application")
st.header("Streamlit Application")
st.subheader("This is a sub header")
st.text("Mini test")


#CARACTERES SPECIAUX EN GRAS ET EN ITALIQUES

st.markdown("**Hello** Bienvenue sur mon application")
st.metric(label="wind speed", value="20 km/h", delta="1.2 km/h")

#FICHIERS AUDIO ET VIDEO
st.image("elfe.jpg", caption="Image d'un elfe",width=300)
#st.audio("audio.mp3")
st.video("KPOP.mp4")

#SELECTEURS
state= st.checkbox('Checkbox', value = True)
if state:
    st.write("Le checkbox est coché")
else:
    pass

radio_btn= st.radio("Choisissez une option", ("JOUEZ", "DANSEZ", "DORMIR"))
btn= st.button("Cliquez ici")
select = st.selectbox("What is your favorite artist", ("Ed Sheeran", "Gims", "KPDH"))

btn=st.button("Afficher la sélection")
multiselect=st.multiselect("What are your favorite artists", ("Ed Sheeran", "Gims", "KPDH"))

#IMPORT DES DONNEES

#UPLOADER UNE IMAGE
image= st.file_uploader("Upload an image", type=["jpg", "png"])
if image is not None:
    st.image(image, caption="Image téléchargée", use_column_width=True)

st.slider('"This is a slider"',min_value=50, max_value=100, value=70, step=1)    
st.text_input("Entrez votre nom", placeholder="Votre nom ici",max_chars=50)
st.text_area("Entrez votre adresse", placeholder="Votre adresse ici")
st.date_input("Choisissez une date")


