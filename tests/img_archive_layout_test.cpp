#include "formats/ImgArchive.hpp"

#include <array>
#include <cassert>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <vector>

namespace {

void writeU32(std::vector<std::uint8_t>& bytes, std::size_t offset, std::uint32_t value) {
    bytes[offset + 0] = static_cast<std::uint8_t>(value);
    bytes[offset + 1] = static_cast<std::uint8_t>(value >> 8u);
    bytes[offset + 2] = static_cast<std::uint8_t>(value >> 16u);
    bytes[offset + 3] = static_cast<std::uint8_t>(value >> 24u);
}

void writeSequence(std::vector<std::uint8_t>& bytes,
                   std::size_t offset,
                   std::uint16_t interval,
                   std::uint8_t frameCount,
                   std::uint8_t altFlag) {
    bytes[offset + 0] = static_cast<std::uint8_t>(interval);
    bytes[offset + 1] = static_cast<std::uint8_t>(interval >> 8u);
    bytes[offset + 2] = frameCount;
    bytes[offset + 3] = altFlag;
}

} // namespace

int main() {
    using namespace n3d::img;

    static_assert(sequenceDefinitionOffset(SequenceBank::LowSelector, 0) == 0x0800);
    static_assert(sequenceDefinitionOffset(SequenceBank::LowSelector, 1) == 0x085A);
    static_assert(sequenceDefinitionOffset(SequenceBank::LowSelector, 255) == 0x61A6);
    static_assert(sequenceDefinitionOffset(SequenceBank::HighSelector, 0) == 0x6200);
    static_assert(sequenceDefinitionOffset(SequenceBank::HighSelector, 255) == 0xBBA6);
    for (unsigned i = 0; i < 256; ++i) {
        const auto id = static_cast<std::uint8_t>(i);
        assert(sequenceDefinitionOffset(SequenceBank::LowSelector, id) == 0x800 + i * 90);
        assert(sequenceDefinitionOffset(SequenceBank::HighSelector, id) == 0x6200 + i * 90);
        assert(!sequenceDefinitionOverlapsImageDirectories(SequenceBank::LowSelector, id));
        assert(!sequenceDefinitionOverlapsImageDirectories(SequenceBank::HighSelector, id));
    }

    constexpr std::size_t imageOffset = 0xBC00;
    std::vector<std::uint8_t> bytes(imageOffset + 11, 0);
    writeU32(bytes, 4, static_cast<std::uint32_t>(imageOffset));
    writeU32(bytes, kObjectImageDirectoryOffset + 5 * 4,
             static_cast<std::uint32_t>(imageOffset));

    // A 1x1 frame: 10-byte header followed by one pixel.
    bytes[imageOffset] = 1;
    bytes[imageOffset + 1] = 1;
    bytes[imageOffset + 10] = 0x7F;

    writeSequence(bytes, 0x0800 + 23 * 90, 300, 2, 1);
    writeSequence(bytes, 0x6200, 100, 3, 0);

    const auto path = std::filesystem::temp_directory_path() / "n3d_img_archive_layout_test.img";
    {
        std::ofstream out(path, std::ios::binary);
        out.write(reinterpret_cast<const char*>(bytes.data()),
                  static_cast<std::streamsize>(bytes.size()));
        assert(out.good());
    }

    const auto archive = n3d::ImgArchive::load(path);
    std::filesystem::remove(path);

    assert(archive.wallSlotOffsets().size() == kImageIndexEntries);
    assert(archive.objectSlotOffsets().size() == kImageIndexEntries);
    assert(archive.slotOffsets().size() == kImageIndexEntries);
    assert(archive.wallSlotOffsets()[1] == imageOffset);
    assert(archive.objectSlotOffsets()[5] == imageOffset);
    assert(archive.frames().size() == 1);
    assert(archive.frameAtExactOffset(static_cast<std::uint32_t>(imageOffset)) == 0);

    assert(archive.hasSequenceDefinitions());
    const auto* low = archive.sequenceDefinition(SequenceBank::LowSelector, 23);
    const auto* high = archive.sequenceDefinition(SequenceBank::HighSelector, 0);
    assert(low && low->intervalMs() == 300 && low->frameCount() == 2 &&
           low->alternateTableFlag() == 1);
    assert(high && high->intervalMs() == 100 && high->frameCount() == 3 &&
           high->alternateTableFlag() == 0);
}
