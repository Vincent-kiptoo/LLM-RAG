from rag.config import INSTRUCTIONS, PROMPT_TEMPLATE

class RAGBase:

    def __init__(
            self,
            index,
            llm_client,
            instructions = INSTRUCTIONS,
            prompt_template = PROMPT_TEMPLATE,
            course = "llm-zoomcamp",
            model = "openai/gpt-oss-120b") -> None:

        self.index = index
        self.llm_client = llm_client
        self.instructions = instructions
        self.prompt_template = prompt_template
        self.course =course
        self.model = model

    def search(self, query, num_results = 8):
        boost_dict = {"question": 3.0, "section": 0.5}
        filter_dict = {"course": self.course}

        return self.index.search(query, num_results, boost_dict, filter_dict)

    def build_context(self, search_results):
        lines = []

        for doc in search_results:
            lines.append(doc["section"])
            lines.append("Q: " + doc["question"])
            lines.append("A: " + doc["answer"])
            lines.append("")

            return "\n".join(lines).strip()

    def build_prompt(self, query, search_results):
        pass
    # To be continued