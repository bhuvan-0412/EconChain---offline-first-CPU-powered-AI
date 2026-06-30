from typing import Dict, Any, Protocol
import streamlit as st


class SessionProvider(Protocol):
    def __contains__(self, key: str) -> bool: ...

    def __getitem__(self, key: str) -> Any: ...

    def __setitem__(self, key: str, value: Any) -> None: ...

    def get(self, key: str, default: Any = None) -> Any: ...

    def rerun(self) -> None: ...


class StreamlitSessionProvider:
    def __contains__(self, key: str) -> bool:
        return key in st.session_state

    def __getitem__(self, key: str) -> Any:
        return st.session_state[key]

    def __setitem__(self, key: str, value: Any) -> None:
        st.session_state[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return st.session_state.get(key, default)

    def rerun(self) -> None:
        st.rerun()


class InMemorySessionProvider:
    def __init__(self) -> None:
        self.state: Dict[str, Any] = {}

    def __contains__(self, key: str) -> bool:
        return key in self.state

    def __getitem__(self, key: str) -> Any:
        return self.state[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.state[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self.state.get(key, default)

    def rerun(self) -> None:
        pass


# Default provider acts as a proxy to Streamlit session state in production
_session_provider: SessionProvider = StreamlitSessionProvider()


def set_session_provider(provider: SessionProvider) -> None:
    global _session_provider
    _session_provider = provider


def get_session_provider() -> SessionProvider:
    return _session_provider


def init_session() -> None:
    """Initializes the secure auth state context."""
    state = get_session_provider()
    if "authenticated" not in state:
        state["authenticated"] = False
    if "user_id" not in state:
        state["user_id"] = None
    if "username" not in state:
        state["username"] = None
    if "full_name" not in state:
        state["full_name"] = None


def login_user_session(user_row: Dict[str, Any]) -> None:
    state = get_session_provider()
    state["authenticated"] = True
    state["user_id"] = user_row["id"]
    state["username"] = user_row["username"]
    state["full_name"] = user_row["full_name"]


def logout_user_session() -> None:
    state = get_session_provider()
    state["authenticated"] = False
    state["user_id"] = None
    state["username"] = None
    state["full_name"] = None
    state.rerun()
