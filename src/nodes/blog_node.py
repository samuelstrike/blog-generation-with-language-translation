from src.states.blogstate import BlogState
from langchain_core.messages import SystemMessage, HumanMessage
from src.states.blogstate import Blog
class BlogNode:
    """
    A class representing a blog node in a blogging system.
    """
    def __init__(self,llm):
        self.llm =llm


    def title_creation(self, state:BlogState):
        """
        create a title for the blog post
        """

        if "topic" in state and state["topic"]:
            prompt ="""
            You are an expert blog content writer. Use Markdown formatting. Generate a blog title
            for the {topic}. The title should be creative and SEO friendly.
            """

            system_message =prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)
            
            return {"blog":{"title":response.content}}
        
    def content_generation(self, state: BlogState):
        """
        Generate content for the blog post based on the title.
        """
        if "topic" in state and state["topic"]:
            system_prompt = """
            You are an expert blog  writer. Use Markdown formatting. Generate detailed blog content with the
            detailed breakdown for the {topic}
        
            """
            system_message = system_prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)
            
            return {"blog":{"title":state["blog"]["title"], "content":response.content}}
        
    def translation(self, state: BlogState):
        """
        Translate the blog content to the specified language.
        """
        translation_prompt ="""
        Translate the following content into {current_language}.
        - Maintain the original tone, style and formatting.
        - Adapt cultural references and idioms to be appropraite for {current_language}.

        ORIGINAL CONTENT:
        {blog_content}
        """

        blog_content = state["blog"]["content"]

        messages =[
            HumanMessage(translation_prompt.format(
                current_language=state["current_language"], 
                blog_content=blog_content
            ))
        ]

        translation_content= self.llm.with_structured_output(Blog).invoke(messages)

        return {
            "blog":{
                "title": state["blog"]["title"],
                "content": translation_content.content
            }
        }
    
    def route(self, state: BlogState):
        return {
            "current_language": state["current_language"]
        }
    
    def route_decision(self, state: BlogState):
        """
        Route the content to the respective translation function
        """
        if state["current_language"] == "german":
            return "german"
        elif state["current_language"] == "french":
            return "french"
        else:
            return state["current_language"]
    