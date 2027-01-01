#import "cover.typ": cover

// The Modern cover uses the Classic's art and wrap. Its back quotes the
// Modern English chapter 6, which follows the BSB in Matthew 13:40–42.
#show regex(
  "As therefore the tares are gathered and burned in the fire, so shall it be\\s+"
  + "in the end of this world\\. The Son of man shall send forth his angels, and\\s+"
  + "they shall gather out of his kingdom all things that offend, and them that\\s+"
  + "do iniquity, and shall cast them into a furnace of fire\\."
): [
  As the weeds are collected and burned in the fire, so will it be at the end
  of the age. The Son of Man will send out His angels, and they will weed out
  of His kingdom every cause of sin and all who practice lawlessness. And they
  will throw them into the fiery furnace.
]

#cover(edition: [Modern English])
