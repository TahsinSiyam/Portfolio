import streamlit as sl
import pandas as pd
import io


sl.title("CSV to Excel Converter")
uploaded_file = sl.file_uploader("Upload Your CSV")


if uploaded_file is not None:
    with sl.spinner('Leave Everything on us...'):
        df = pd.read_csv(uploaded_file)
        sl.write("Filename: ",uploaded_file.name)
        sl.dataframe(df)

        output = io.BytesIO()

        df.to_excel(output,index=False)
        output.seek(0)

        sl.download_button(label="Download as Excel",data=output,
                           file_name=f"{uploaded_file.name.split('.')[0]}.xlsx",
                           mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                           )
    
        sl.success("Done!")
    
    
