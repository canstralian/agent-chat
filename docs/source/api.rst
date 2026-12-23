Chat API
========

Incoming events
---------------

.. autoapiclass:: src.agents.agent.MessagesEvent
   :members:
   :undoc-members:

.. autoapiclass:: src.agents.agent.EndEvent
   :members:
   :undoc-members:

Conversation state
------------------

.. autoapiclass:: src.agents.agent.AgentChat
   :members: run
   :undoc-members:

   The handler keeps history on the agent instance. See
   :doc:`conversation` for a worked turn and the client mapping caveat.

The instance fields and event methods share names. The excerpts below come
directly from the method definitions, so you can see their Python signatures
even when a static analyser reports only the fields.

.. literalinclude:: ../../agent_chat/src/agents/agent.py
   :pyobject: AgentChat.messages
   :language: python
   :dedent:

.. literalinclude:: ../../agent_chat/src/agents/agent.py
   :pyobject: AgentChat.end
   :language: python
   :dedent:

Message generation
------------------

.. autoapiclass:: src.functions.llm_chat.Message
   :members:
   :undoc-members:

.. autoapiclass:: src.functions.llm_chat.LlmChatInput
   :members:
   :undoc-members:

   Supply a message list when setting ``system_content``. The function
   appends that system message to the list it receives.

.. autoapifunction:: src.functions.llm_chat.llm_chat

   Running this function needs provider credentials and can send the
   conversation to a remote service. Building these pages reads the source
   file locally.
