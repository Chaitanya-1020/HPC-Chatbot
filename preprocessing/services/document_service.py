"""
Document Service

Responsible for

1. Validation
2. Metadata enrichment
3. Document ID generation
4. Saving JSONL
"""

import json


class DocumentService:

    def __init__(self):

        self.counter = 0

    def generate_id(self, dataset):

        self.counter += 1

        return f"{dataset}_{self.counter:06d}"

    def validate(self, document):

        if document.page_content.strip() == "":

            return False

        return True

    def enrich_metadata(self, document, dataset):

        document.metadata["id"] = self.generate_id(dataset)

        document.metadata["dataset"] = dataset

        return document

    def write(self, writer, document):

        writer.write(

            json.dumps(

                {

                    "page_content": document.page_content,

                    "metadata": document.metadata

                },

                ensure_ascii=False

            )

        )

        writer.write("\n")