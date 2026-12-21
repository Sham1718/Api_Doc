"""Safe error types. Spring Boot only ever sees these codes, never raw provider errors."""


class AiServiceError(Exception):
    def __init__(self, code: str, message: str, retryable: bool = False, http_status: int = 502):
        super().__init__(message)
        self.code = code
        self.message = message
        self.retryable = retryable
        self.http_status = http_status


class ProviderTimeout(AiServiceError):
    def __init__(self):
        super().__init__("PROVIDER_TIMEOUT", "The AI provider took too long to answer.", True, 504)


class ProviderRateLimit(AiServiceError):
    def __init__(self):
        super().__init__("PROVIDER_RATE_LIMIT", "The AI provider rate limit was reached.", True, 429)


class ProviderUnavailable(AiServiceError):
    def __init__(self):
        super().__init__("PROVIDER_UNAVAILABLE", "The AI provider is unavailable.", True, 502)


class InvalidModelOutput(AiServiceError):
    def __init__(self):
        super().__init__("INVALID_MODEL_OUTPUT", "The AI answer did not match the required format.", True, 502)
