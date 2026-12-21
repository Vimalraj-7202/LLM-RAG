
def text_chunk(text:str,chunk_size:int,chunk_overlap:int):
    chunks=[]
    step=chunk_size-chunk_overlap
    for i in range(0,len(text),step):
        chunk=text[i:i+chunk_size]
        chunks.append(chunk)
        print("Chunked text:",chunk)
    return  chunks
