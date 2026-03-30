from langchain_community.document_loaders import WebBaseLoader

url = "https://www.apple.com/in/store?afid=p240%7Cgo~cmp-11116556120~adg-179254536873~ad-799103667028_kwd-10778630~dev-c~ext-~prd-~mca-~nt-search&cid=aos-in-kwgo-txt-brand-brand--"
data = WebBaseLoader(url)
docs = data.load()
# print(len(docs))
print(docs[0].page_content)