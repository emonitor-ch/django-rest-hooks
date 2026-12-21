from django.dispatch import Signal


hook_event = Signal()  # sends: action, instance
raw_hook_event = Signal()  # sends: event_name, payload, user
hook_sent_event = Signal()  # sends: payload, instance, hook
