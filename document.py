from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from unstructured.partition.pdf import partition_pdf

#Loading PDF
loader=partition_pdf(
    filename='python.pdf',
    strategy="auto",
    infer_table_structure=True,
    extract_images_in_pdf=True,
    chunking_strategy="by_title",
    extract_image_block_types=["Image","Figure"],
    extract_image_block_output_dir="pdf_images"
)
docs=[]
for element in loader:
    if element.text:
        docs.append(
            Document(
                page_content=element.text if element.text else "",
                metadata={
                    "category": str(element.category),
                    "page": int(element.metadata.page_number)
                            if element.metadata.page_number else -1,
                    "type": str(element.category),
                    "section": str(element.metadata.section)
                            if hasattr(element.metadata,"section") else "None",
                    "image_path":None,
                    "source": 'python.pdf'
            }
        )
    )

    image_path = getattr(element.metadata, "image_path", None)

    caption = element.text if element.text else "figure illustration diagram chart graph"
    if image_path:
        images = image_path if isinstance(image_path, list) else [image_path]

        for img in images:
            docs.append(
                Document(
                    page_content=f"""Figure from PDF. 
                    Caption:{caption}
                    Image file:{img}""",
                    metadata={
                        "page": getattr(element.metadata, "page_number", -1),
                        "type": "image",
                        "image_path": img,
                        "source": "python.pdf"
                    }
                )
            )

#text splitter
text_docs=[d for d in docs if d.metadata.get("type") != "image"]
text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=300,
    separators=["\n\n","\n"," ",""]
)

doc=text_splitter.split_documents(text_docs)

#final docs
image_docs = [d for d in docs if d.metadata.get("type") == "image"]

final_docs = doc + image_docs


