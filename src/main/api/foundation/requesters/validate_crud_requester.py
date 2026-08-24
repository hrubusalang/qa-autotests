from main.api.configs.config import Config
from main.api.foundation.http_requester import HttpRequester
from main.api.foundation.requesters.crud_requester import CrudRequester
from main.api.models.base_model import BaseModel
from typing import Optional
import allure


class ValidateCrudRequester(HttpRequester):
    def __init__(self, request_spec, endpoint, response_spec, validate_response=True):
        super().__init__(request_spec, endpoint, response_spec)
        self.validate_response = validate_response
        self.crud_requester = CrudRequester(
            request_spec=request_spec,
            endpoint=endpoint,
            response_spec=response_spec
        )

    def post(self, model: Optional[BaseModel] = None) -> Optional[BaseModel]:
        response = self.crud_requester.post(model)
        with allure.step(f"POST {Config.fetch("backendUrl")}{self.endpoint.value.url} and Validated Model"):
            allure.attach(f"Validated Model response: {self.endpoint.value.response_model.__name__}")
        self.response_spec(response)

        if self.validate_response:
            return self.endpoint.value.response_model.model_validate(response.json())

        return response

    def delete(self, user_id: int):
        response = self.crud_requester.delete(user_id)
        self.response_spec(response)

        if self.validate_response:
            return self.endpoint.value.response_model.model_validate(response.json())

        return response