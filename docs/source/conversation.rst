Follow one turn
===============

Start at the Python boundary
----------------------------

The :py:class:`~src.agents.agent.MessagesEvent` model takes a list of
messages. This is a sample value for the Python model.

.. code-block:: json

   {
     "messages": [
       {"role": "user", "content": "What did we agree to test?"}
     ]
   }

Each message carries a role and text. Accepted roles are ``system``,
``user`` and ``assistant``. Use synthetic examples when experimenting.
The example logs message content.

.. important::

   The sample client in ``agent_chat/event_agent.py`` sends a singular
   ``message`` event and a flat ``content`` field. The Python handler is
   named ``messages`` and takes the list shown above. Check the active
   Restack registration and event mapping before treating either form
   as a wire protocol.

Trace the reply
---------------

#. The handler extends its in-memory list with the incoming messages.
#. It passes the accumulated history to
   :py:func:`~src.functions.llm_chat.llm_chat` through a Restack step
   with a 120-second start-to-close timeout.
#. The function returns a dictionary with ``role`` and ``content``.
   The handler appends that reply and returns the conversation.

For the next turn, supply only the new messages at the handler boundary.
Resending the entire transcript would append earlier turns again.
The handler's return annotation uses ``list[Message]``, while the function
constructs a dictionary. Check how your SDK serialises the result.

End the conversation
--------------------

The run method waits for the end flag. The end handler sets it to true
when called, regardless of the boolean in the event. Both ``messages``
and ``end`` also appear as instance attributes in the example.
Confirm event dispatch with the SDK before relying on direct method calls.
