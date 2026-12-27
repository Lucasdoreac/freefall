import Foundation
import Testing
@testable import FreefallApp
@testable import FreefallClient

@MainActor
@Test func replacingTestVoiceStopsThePreviousSpeaker() throws {
    final class FakeSpeaker: SpeechEngine {
        let name = "fake"
        var stops = 0
        func speak(_ text: String) {}
        func stop() { stops += 1 }
    }

    let suite = "freefall.test-voice-replacement"
    let store = try #require(UserDefaults(suiteName: suite))
    store.removePersistentDomain(forName: suite)
    defer { store.removePersistentDomain(forName: suite) }
    let state = AppState(store: store)
    let previous = FakeSpeaker()
    let replacement = FakeSpeaker()

    state.replaceTestVoice(with: previous)
    state.replaceTestVoice(with: replacement)

    #expect(previous.stops == 1)
    #expect(state.testVoice === replacement)
}
