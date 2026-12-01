from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import TripoClient, TripoError


class AceTripoProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            TripoClient(credentials.get("acedata_bearer_token")).validate()
        except (TypeError, ValueError, TripoError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
