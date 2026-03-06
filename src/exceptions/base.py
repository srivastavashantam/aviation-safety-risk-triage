# Python ka built-in Exception class inherit kar rahe hain
# Ye class aviation safety domain ke saare custom errors ka base banegi
class AviationSafetyException(Exception):
    """
    Base exception for all aviation safety domain errors.

    Matlab:
    - Is project ke andar jitne bhi custom errors honge
    - Sab isi class se inherit karenge
    - Isse ek common structure aur consistency milti hai
    """

    def __init__(self, message: str, error_code: str | None = None):
        """
        Constructor method (jab exception create hota hai tab call hota hai)

        Parameters:
        - message (str):
          Human-readable error message
          Jo developer ya logs me clearly dikhe

        - error_code (str | None):
          Optional short error identifier
          Example: DATA_001, AGENT_002, CONFIG_001
          Agar error_code na diya ho to None rahega
        """

        # Parent Exception class ko message pass kar rahe hain
        # Ye important hai taaki Python ka default exception behavior intact rahe
        super().__init__(message)

        # Message ko instance variable me store kar rahe hain
        # Taaki baad me access kiya ja sake
        self.message = message

        # Error code ko bhi instance variable me store kar rahe hain
        # Ye optional hai (None bhi ho sakta hai)
        self.error_code = error_code

    def __str__(self) -> str:
        """
        Ye method decide karta hai ki:
        jab exception ko print kiya jaaye
        ya logs me string ke form me convert kiya jaaye
        to output kaisa dikhe
        """

        # Agar error_code present hai (None nahi hai)
        if self.error_code:
            # Error code + message ko ek clean format me return karo
            # Example output:
            # [DATA_001] Missing Narrative
            return f"[{self.error_code}] {self.message}"

        # Agar error_code nahi diya gaya
        # Sirf simple message return karo
        return self.message


# Ye exception data validation se related problems ke liye use hogi
class DataValidationError(AviationSafetyException):
    """
    Ye exception tab raise hoti hai jab:

    - Input data me required fields missing ho
      (jaise Narrative, Date, Location, etc.)
    - Data ka format ya value invalid ho
      (jaise negative altitude, wrong date format)

    Ye AviationSafetyException se inherit karti hai
    isliye same error structure follow karegi
    """

    # pass ka matlab:
    # Is class me koi extra logic add nahi kar rahe
    # Base class ka behavior hi kaafi hai
    pass


# Ye exception agent execution failures ke liye hai
class AgentExecutionError(AviationSafetyException):
    """
    Ye exception tab raise hoti hai jab koi agent
    execution ke time fail ho jaaye

    Examples:
    - LLM response empty ya invalid ho
    - Timeout ho jaaye
    - Parsing / reasoning fail ho jaaye
    - Agent ka internal logic crash kar jaaye

    Ye bhi AviationSafetyException se inherit karti hai
    """

    # Abhi ke liye koi extra behavior nahi chahiye
    # Sirf semantic clarity ke liye alag class
    pass


# Ye exception configuration aur environment related issues ke liye hai
class ConfigurationError(AviationSafetyException):
    """
    Ye exception tab raise hoti hai jab:

    - Environment variables missing ho
      (jaise OPENAI_API_KEY)
    - .env file load na ho
    - Configuration values invalid ho
      (jaise unsupported model name)

    Isse startup aur runtime config issues clearly identify hote hain
    """

    # Base exception ka behavior hi use kar rahe hain
    pass