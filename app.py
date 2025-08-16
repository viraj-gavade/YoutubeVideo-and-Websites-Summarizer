import validators
import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_groq.chat_models import ChatGroq
from langchain.chains.summarize import load_summarize_chain
from langchain.document_loaders import YoutubeLoader , UnstructuredURLLoader
import os
from dotenv import load_dotenv
load_dotenv()


grok_api_key = os.getenv('GROQ_API_KEY')
llm = ChatGroq(api_key=grok_api_key,model='gemma2-9b-it')

## Defining prompt
prompt_template = '''

Provide a summary of the following content in 300 words
Content: {text}
'''


prompt = PromptTemplate(
    input_variables=['text'],
    template=prompt_template
)
## Streamlit app 

st.set_page_config(page_title='Lanchain : Summarize Text from Webiste',page_icon='🚀')
st.title('LangChain : Summarize Text From  Webiste')
st.subheader('Summarize Any URL')




genric_url = st.text_input('URL',label_visibility='collapsed')


if st.button('Summarize Website'):
    ## Validating the 
    if not genric_url.strip():
        st.error('Please provide the required info to get started')
    elif not validators.url(genric_url):
        st.error('Please provide the valid url it can be either youtube url or any website url')

    else:
        try:
            with st.spinner('Waiting...'):
                if 'youtube.com' in genric_url:
                    loader = YoutubeLoader.from_youtube_url(genric_url,add_video_info=True)

                else:
                    loader = UnstructuredURLLoader(urls=[genric_url],ssl_verify=False,headers = {
                                                                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                                                                "AppleWebKit/537.36 (KHTML, like Gecko) "
                                                                                "Chrome/118.0.0.0 Safari/537.36",
                                                                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,"
                                                                            "image/avif,image/webp,image/apng,*/*;q=0.8",
                                                                    "Accept-Language": "en-US,en;q=0.9",
                                                                    "Connection": "keep-alive",
                                                                    "Cache-Control": "no-cache"
                                                                                                    })
                docs = loader.load()

                ## Chain for summarization 

                sum_chain = load_summarize_chain(
                    llm=llm,
                    chain_type='stuff',
                    prompt=prompt )
                
                output_summary = sum_chain.run(docs)

                st.success(output_summary)

        except Exception as e :
            st.exception(f"Error : {e}")