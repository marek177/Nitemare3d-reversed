#pragma once

#include <cstddef>
#include <cstdint>

namespace n3d::img {

inline constexpr std::size_t kImageIndexDirectoryBytes = 0x400;
inline constexpr std::size_t kImageIndexEntries = 0x100;
inline constexpr std::size_t kWallImageDirectoryOffset = 0x000;
inline constexpr std::size_t kObjectImageDirectoryOffset = 0x400;
inline constexpr std::size_t kImageIndexRegionEnd = 0x800;

inline constexpr std::size_t kSequenceDefinitionBytes = 0x5A;
inline constexpr std::size_t kSequenceDefinitionsPerBank = 0x100;
inline constexpr std::size_t kLowSequenceBankOffset = kImageIndexRegionEnd;
inline constexpr std::size_t kHighSequenceBankOffset =
    kLowSequenceBankOffset + kSequenceDefinitionsPerBank * kSequenceDefinitionBytes;
inline constexpr std::size_t kHighSequenceBankEnd =
    kHighSequenceBankOffset + kSequenceDefinitionsPerBank * kSequenceDefinitionBytes;

enum class SequenceBank : std::uint8_t {
    LowSelector,
    HighSelector,
};

constexpr std::size_t sequenceDefinitionOffset(SequenceBank bank,
                                              std::uint8_t selector) noexcept {
    const std::size_t bankIndex =
        bank == SequenceBank::HighSelector ? kSequenceDefinitionsPerBank : 0;
    return kLowSequenceBankOffset +
           (bankIndex + static_cast<std::size_t>(selector)) * kSequenceDefinitionBytes;
}

constexpr bool sequenceDefinitionOverlapsImageDirectories(SequenceBank bank,
                                                           std::uint8_t selector) noexcept {
    const auto begin = sequenceDefinitionOffset(bank, selector);
    const auto end = begin + kSequenceDefinitionBytes;
    return begin < kImageIndexRegionEnd && end > 0;
}

static_assert(kLowSequenceBankOffset == 0x0800);
static_assert(kHighSequenceBankOffset == 0x6200);
static_assert(kHighSequenceBankEnd == 0xBC00);
static_assert(sequenceDefinitionOffset(SequenceBank::LowSelector, 1) == 0x085A);
static_assert(sequenceDefinitionOffset(SequenceBank::LowSelector, 255) == 0x61A6);
static_assert(sequenceDefinitionOffset(SequenceBank::HighSelector, 0) == 0x6200);
static_assert(sequenceDefinitionOffset(SequenceBank::HighSelector, 255) == 0xBBA6);
static_assert(!sequenceDefinitionOverlapsImageDirectories(SequenceBank::LowSelector, 0));
static_assert(!sequenceDefinitionOverlapsImageDirectories(SequenceBank::HighSelector, 0));

} // namespace n3d::img
