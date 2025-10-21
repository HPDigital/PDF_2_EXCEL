"""
PDF_2_EXCEL
"""

#!/usr/bin/env python
# coding: utf-8

# In[17]:


import PyPDF2
import pandas as pd

# Función para extraer el texto de cada página del PDF
def extract_text_from_pdf(pdf_path):
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        text = [page.extract_text() for page in reader.pages]

    text1=text[0][:96]
    text2=text[0][97:]
    print (text2)
    return text2

# Función para procesar el texto y convertirlo en un DataFrame
def process_text_to_dataframe(text_list):
    data = {
        "Account": [],
        "Description": [],
        "Amount": []
    }
    for page in text_list:
        lines = page.split('\n')
        for line in lines:
            parts = line.split(' - ')
            # Asegúrate de que la línea se puede dividir correctamente
            if len(parts) == 2 and ' ' in parts[0]:
                try:
                    account_code, rest = parts[0].split(' ', 1)
                    if ' ' in rest:
                        description, amount = rest.rsplit(' ', 1)
                        data["Account"].append(account_code)
                        data["Description"].append(description)
                        data["Amount"].append(amount.replace(',', ''))
                except ValueError as e:
                    print(f"Error processing line: {line} with error {e}")
    return pd.DataFrame(data)


# Ruta al archivo PDF
pdf_path = r"C:\Users\HP\Downloads\doc.pdf"

# Extrae texto del PDF
extracted_text = extract_text_from_pdf(pdf_path)

# Procesa el texto a DataFrame
df = process_text_to_dataframe(extracted_text)

# Guardar el DataFrame en un archivo Excel
excel_path = r"C:\Users\HP\Downloads\doc.xlsx"
df.to_excel(excel_path, index=False)


# In[5]:


text


# In[10]:


text[10]


# In[ ]:






if __name__ == "__main__":
    pass
