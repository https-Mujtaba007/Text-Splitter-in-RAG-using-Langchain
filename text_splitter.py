from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

text = """ Pakistan national literacy rate stands at approximately 63%,
 which remains among the lowest in South Asia. This overarching statistic 
conceals severe regional and gender-based disparities across the country.
While the federal capital, Islamabad, boasts a literacy rate exceeding 80%,
rural areas in Balochistan and interior Sindh frequently fall below 40%.
Furthermore, a significant gender gap persists nationally; male literacy
hovers around 70%, whereas female literacy lags significantly behind at 
roughly 46%."""

loader = PyPDFLoader('./RAG/TextSplitters/software.pdf')
docs = loader.load()
splitter = CharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 0,
    separator= ''
)
result = splitter.split_documents(docs)
print(result[1].page_content)