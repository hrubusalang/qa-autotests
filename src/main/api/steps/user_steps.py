from main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from main.api.models.create_user_request import CreateUserRequest
from main.api.models.credit_repay_request import CreditRepayRequest
from main.api.models.deposit_request import DepositRequest
from main.api.specs.request_specs import RequestSpecs
from main.api.specs.response_specs import ResponseSpecs
from main.api.steps.base_steps import BaseSteps
from main.api.foundation.endpoint import Endpoint
from main.api.models.transfer_request import TransferRequest
from main.api.models.credit_request import CreditRequestRequest


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created(),
        ).post()
        return response

    def create_account_invalid(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_conflict(),
            validate_response=False
        ).post()
        return response

    def deposit(self, deposit_request: DepositRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.DEPOSIT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def deposit_invalid(self, deposit_request: DepositRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.DEPOSIT,
            ResponseSpecs.request_bad(),
            validate_response=False
        ).post(deposit_request)
        return response

    def transfer(self, transfer_request: TransferRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.TRANSFER,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def transfer_invalid(self, transfer_request: TransferRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.TRANSFER,
            ResponseSpecs.request_bad(),
            validate_response=False
        ).post(transfer_request)
        return response

    def credit_request(self, credit_request: CreditRequestRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def credit_request_invalid(self, credit_request: CreditRequestRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_not_found(),
            validate_response=False
        ).post(credit_request)
        return response

    def credit_repay(self, credit_repay_request: CreditRepayRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response

    def credit_repay_invalid(self, credit_repay_request: CreditRepayRequest, username: str, password: str):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_unprocessable_entity(),
            validate_response=False
        ).post(credit_repay_request)
        return response