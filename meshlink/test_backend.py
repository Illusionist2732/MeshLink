import asyncio

from meshcore import EventType

from meshlink.backend.meshcore_backend import MeshCoreBackend


async def print_event(event):
    print()
    print("=" * 60)
    print(event)
    print(vars(event))
    print("=" * 60)
    print()


async def main():

    backend = MeshCoreBackend()

    await backend.connect()

    backend.subscribe(EventType.CONNECTED, print_event)
    backend.subscribe(EventType.SELF_INFO, print_event)
    backend.subscribe(EventType.CONTACTS, print_event)
    backend.subscribe(EventType.CHANNEL_MSG_RECV, print_event)
    backend.subscribe(EventType.CONTACT_MSG_RECV, print_event)

    print("\nLoading contacts...")
    await backend.load_contacts()

    print("\n========== SELF ==========")
    print(backend.get_self_info())

    print("\n======== CONTACTS ========")
    print(backend.get_contacts())

    print("\nRequesting radio stats...")
    await backend.get_radio_stats()

    print("\nListening...\n")

    while True:
        await asyncio.sleep(1)


asyncio.run(main())