# Audit configuration change response

1. Establish the event time, affected account or subscription, actor, operation and correlation identifier. Preserve the original event in an approved evidence store.
2. Compare the operation with authorised change records. Confirm whether logging delivery is still functioning using an independent source.
3. Escalate unexplained changes to the incident owner. Assess the actor's privileges and other recent control-plane operations.
4. With authorised change approval, restore the expected logging configuration and contain compromised access if indicated. Avoid deleting evidence or disabling unrelated services.
5. Verify delivery with a benign test event and record any coverage gap. Review affected systems and document the incident timeline.

Successful configuration changes are not proof of compromise. Failed operations may also warrant investigation but are outside the supplied detection predicates. No automated containment is implemented.
