# backend/app/core/container.py

from app.core.ai_orchestrator import AIOrchestrator
import threading

class Container:
    """Dependency injection container with lazy initialization"""
    
    def __init__(self):
        self._orchestrator = None
        self._lock = threading.Lock()
    
    @property
    def orchestrator(self):
        """Lazy initialization of orchestrator"""
        if self._orchestrator is None:
            with self._lock:
                if self._orchestrator is None:
                    self._orchestrator = AIOrchestrator()
        return self._orchestrator
    
    def reset(self):
        """Reset orchestrator (useful for testing)"""
        with self._lock:
            self._orchestrator = None

# Create singleton instance
container = Container()
orchestrator = container.orchestrator  # This will initialize once